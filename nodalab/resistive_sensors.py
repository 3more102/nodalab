"""Resistive transducers, calibration and transient stimulus profiles."""
from dataclasses import dataclass
from math import cos, exp, expm1, isfinite, pi


@dataclass(frozen=True)
class Field:
    label: str
    default: float
    minimum: float
    maximum: float

    def bounded(self, raw):
        try:
            value = float(raw)
        except (ValueError, TypeError, OverflowError):
            return self.default
        return min(self.maximum, max(self.minimum, value)) if isfinite(value) else self.default


@dataclass(frozen=True)
class Sensor:
    name: str
    unit: str
    stimulus: Field
    parameters: dict[str, Field]

    def settings(self, values=None):
        values = values if isinstance(values, dict) else {}
        return {key: field.bounded(values.get(key)) for key, field in self.parameters.items()}


_TEMPERATURE = Field('Temperature (°C)', 25, -40, 125)
_R25 = Field('Resistance at 25 °C (Ω)', 10000, 1, 1e7)
SENSORS = {
    'PTC_SWITCH': Sensor('Switching PTC', '°C', _TEMPERATURE, {
        'cold': Field('Cold resistance (Ω)', 10, .01, 1e5),
        'hot': Field('Hot resistance (Ω)', 10000, 1, 1e8),
        'trip': Field('Transition center (°C)', 75, -30, 115),
        'span': Field('Transition width (°C)', 20, 1, 20),
    }),
    'FSR': Sensor('Force-sensitive resistor', 'N', Field('Force (N)', 1, 0, 1000), {
        'r1': Field('Resistance at 1 N (Ω)', 10000, 1, 1e7),
        'exponent': Field('Force exponent', .8, .05, 2),
        'open': Field('Unloaded resistance (Ω)', 1e7, 1, 1e10),
    }),
    'SHUNT': Sensor('Current shunt', '°C', _TEMPERATURE, {
        'milliohms': Field('Resistance at 25 °C (mΩ)', 10, .01, 1000),
        'alpha': Field('Thermal coefficient (ppm/K)', 50, -1000, 5000),
    }),
    'LDR': Sensor('Photoresistor', 'lx', Field('Illuminance (lx)', 10, 0, 1e6), {
        'r10': Field('Resistance at 10 lx (Ω)', 10000, 1, 1e7),
        'gamma': Field('Light exponent (γ)', .7, .05, 2),
        'dark': Field('Dark resistance (Ω)', 1e6, 1, 1e10),
    }),
    'NTC': Sensor('NTC thermistor', '°C', _TEMPERATURE, {
        'r25': _R25, 'beta': Field('Beta (K)', 3950, 100, 7000),
    }),
    'PTC': Sensor('Linear PTC', '°C', _TEMPERATURE, {
        'r25': _R25, 'alpha': Field('Thermal coefficient (ppm/K)', 3850, 1, 10000),
    }),
    'STRAIN': Sensor('Strain gauge', 'µε', Field('Strain (µε)', 0, -10000, 10000), {
        'r0': Field('Unstrained resistance (Ω)', 350, 1, 1e7),
        'gf': Field('Gauge factor', 2, .01, 50),
    }),
}


def resistance(kind, stimulus, settings=None):
    sensor = SENSORS[kind]
    x = sensor.stimulus.bounded(stimulus)
    p = sensor.settings(settings)
    if kind == 'PTC_SWITCH':
        # Smooth interpolation in log resistance, flat outside the transition.
        u = min(1., max(0., .5 + (x - p['trip']) / p['span']))
        return p['cold'] * max(1., p['hot'] / p['cold']) ** (u*u*(3-2*u))
    if kind == 'FSR':
        limit = max(p['open'], p['r1'])
        return limit if x <= 1e-12 else min(limit, p['r1'] * x ** -p['exponent'])
    if kind == 'SHUNT':
        return p['milliohms'] * .001 * (1 + p['alpha'] * 1e-6 * (x - 25))
    if kind == 'NTC':
        return p['r25'] * exp(p['beta'] * (1 / (273.15 + x) - 1 / 298.15))
    if kind == 'PTC':
        return p['r25'] * (1 + p['alpha'] * 1e-6 * (x - 25))
    if kind == 'STRAIN':
        return p['r0'] * (1 + p['gf'] * x * 1e-6)
    # Limit the power law at darkness, including exactly zero illumination.
    dark = max(p['dark'], p['r10'])
    return dark if x <= 1e-12 else min(dark, p['r10'] * (x / 10) ** -p['gamma'])


THERMAL = {'NTC', 'PTC', 'PTC_SWITCH', 'SHUNT'}
PROFILES = {'constant': 'Constant', 'step': 'Step', 'ramp': 'Ramp', 'cycle': 'Sinusoidal'}
TIMING = {
    'delay': Field('Delay (s)', 0, 0, 1e6),
    'duration': Field('Ramp time / period (s)', 1, .000001, 1e6),
    'tau': Field('Time constant (s)', .1, .000001, 1e6),
    'theta': Field('Thermal resistance (K/W)', 100, .001, 1e6),
}


def dynamics(kind, raw=None):
    data = raw if isinstance(raw, dict) else {}
    mode = data.get('mode')
    return {
        'mode': mode if isinstance(mode, str) and mode in PROFILES else 'constant',
        'manual': data.get('manual') is True,
        'target': SENSORS[kind].stimulus.bounded(data.get('target')),
        'heating': kind in THERMAL and data.get('heating', kind == 'PTC_SWITCH') is True,
        'lag': data.get('lag') is True,
        **{k: spec.bounded(data.get(k)) for k, spec in TIMING.items()},
    }


def active(settings):
    return settings['heating'] or settings['lag'] or (settings['mode'] != 'constant' and not settings.get('manual'))


@dataclass(frozen=True)
class SensorDrive:
    kind: str
    start: float
    calibration: dict
    profile: dict

    def stimulus(self, time):
        p = self.profile
        elapsed = time - p['delay']
        if elapsed <= 0 or p.get('manual') or p['mode'] == 'constant':
            return self.start
        fraction = elapsed / p['duration']
        if p['mode'] == 'cycle':
            fraction = .5 - .5 * cos(2 * pi * fraction)
        elif p['mode'] == 'step':
            fraction = 1
        return self.start + (p['target'] - self.start) * min(1, fraction)

    def max_step(self):
        p = self.profile
        bound = p['tau'] / 20 if p['heating'] or p['lag'] else float('inf')
        if not p.get('manual') and p['mode'] in ('ramp', 'cycle'):
            bound = min(bound, p['duration'] / 64)
        return bound

    def advance(self, previous, watts, time, dt):
        """First-order response, holding the last accepted electrical power fixed."""
        p = self.profile
        if not (p['lag'] or p['heating']):
            return self.stimulus(time)
        # Split at the onset so a delayed step cannot affect earlier samples.
        start = time - dt
        split = max(start, min(time, p['delay']))
        rise = watts * p['theta'] if p['heating'] else 0
        if p['mode'] == 'ramp' and not p.get('manual'):
            # The limiting first-order solution is exact for a linear input
            # on each segment. Split at both ramp corners, even if one
            # accepted integration step spans the entire ramp.
            end_ramp = max(start, min(time, p['delay'] + p['duration']))
            for a, b in ((start, split), (split, end_ramp), (end_ramp, time)):
                if b <= a:
                    continue
                initial, final = self.stimulus(a), self.stimulus(b)
                z = (b - a) / p['tau']
                if z == 0.0:
                    continue  # response below representable step/tau ratio
                gain = -expm1(-z)
                # 1 - (1 - exp(-z)) / z, without subtracting near equals.
                shape = z * (.5 + z * (-1/6 + z * (1/24 - z/120))) if z < .001 else 1 - gain / z
                previous += (initial + rise - previous) * gain + (final - initial) * shape
            return previous
        for a, b in ((start, split), (split, time)):
            if b > a:
                target = self.stimulus((a + b) / 2) + rise
                previous += (target - previous) * -expm1(-(b - a) / p['tau'])
        return previous

    def ohms(self, state):
        return resistance(self.kind, state, self.calibration)
