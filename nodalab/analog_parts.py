"""Catalog presets for named analog components."""
from dataclasses import dataclass
from math import exp

from nodalab.resistive_sensors import SENSORS


@dataclass(frozen=True)
class AnalogPart:
    symbol: str
    reference: str
    value: float
    unit: str


@dataclass(frozen=True)
class DiodePreset:
    saturation_current: float
    ideality: float
    series_resistance: float
    # Vz, test current, and dynamic resistance at the test current.
    breakdown: tuple[float, float, float] | None = None

    @property
    def reverse_knee(self) -> float:
        if self.breakdown is None:
            return 0.0
        voltage, current, resistance = self.breakdown
        return voltage - current * resistance


# Nominal forward fits at room temperature. Source data in docs/component-library.md.
# Vishay 1N4728A–1N4761A. Vz (V), Izt (mA), Zzt max (ohms).
ZENER_POINTS = (
    (3.3, 76, 10), (3.6, 69, 10), (3.9, 64, 9), (4.3, 58, 9),
    (4.7, 53, 8), (5.1, 49, 7), (5.6, 45, 5), (6.2, 41, 2),
    (6.8, 37, 3.5), (7.5, 34, 4), (8.2, 31, 4.5), (9.1, 28, 5),
    (10, 25, 7), (11, 23, 8), (12, 21, 9), (13, 19, 10),
    (15, 17, 14), (16, 15.5, 16), (18, 14, 20), (20, 12.5, 22),
    (22, 11.5, 23), (24, 10.5, 25), (27, 9.5, 35), (30, 8.5, 40),
    (33, 7.5, 45), (36, 7, 50), (39, 6.5, 60), (43, 6, 70),
    (47, 5.5, 80), (51, 5, 95), (56, 4.5, 110), (62, 4, 125),
    (68, 3.7, 150), (75, 3.3, 175),
)
RECTIFIERS = tuple(f'1N400{i}' for i in range(1, 8))
DIODE_MODELS = {
    '1N4148': DiodePreset(2.5e-9, 1.8, 0.65),
    **dict.fromkeys(RECTIFIERS, DiodePreset(1.5e-9, 1.9, 0.10)),
    'BAT54': DiodePreset(2e-7, 1.1, 2.2),
    'SS14': DiodePreset(1e-5, 1.15, 0.12),
    **{f'1N{i}A': DiodePreset(1e-9, 1.8, 0.2, (v, ma / 1000, z))
       for i, (v, ma, z) in enumerate(ZENER_POINTS, 4728)},
}

# NTCLE100E3 nominal resistance at 25 °C and B(25/85) in kelvin.
NTC_MODELS = {
    'NTCLE100E3103JB0': (10_000.0, 3977.0),
    'NTCLE100E3104JB0': (100_000.0, 4190.0),
}

# Minimum supply span and nominal lower / upper output headroom.
OP_AMPS = {
    'LM741': (20.0, 2.0, 2.0),
    'TL081': (4.5, 1.5, 1.5),
    'LM321': (3.0, 0.02, 1.5),
}
# Minimum supply, output at 0 °C, slope in V/°C, and modeled temperature limits.
VOLTAGE_SENSORS = {
    'LM35': (4.0, 0.0, 0.010, 0.0, 150.0),
    'TMP36': (2.7, 0.5, 0.010, -40.0, 125.0),
    'TMP37': (2.7, 0.0, 0.020, 5.0, 100.0),
}
RTD_RESISTANCES = {'PT100': 100.0, 'PT1000': 1000.0}
# Nominal output, typical dropout and quiescent current (V, V, A).
FIXED_REGULATORS = {
    **{f'78{v:02}': (float(v), 2.0, 0.006) for v in (5, 6, 8, 9, 12, 15, 18, 24)},
    '7912': (-12.0, 1.1, 0.003),
}
TRANSFORMERS = ('XFMR', 'XFMR_CT')
CAPACITOR_TYPES = ('C', 'C_ELECTROLYTIC', 'C_CERAMIC')
TEMPERATURE_RANGES = {
    **dict.fromkeys(RTD_RESISTANCES, (-200.0, 850.0)),
    **dict.fromkeys(NTC_MODELS, (-40.0, 125.0)),
    **{kind: params[-2:] for kind, params in VOLTAGE_SENSORS.items()},
}
# Representative DC gains per selection group. Voltage limits are not simulated.
SOT23_BJTS = {
    f'BC{family}{group}': AnalogPart(symbol, 'Q', gain, 'hFE')
    for symbol, families in [('BJT_NPN', (846, 847, 848)), ('BJT_PNP', (856, 857, 858))]
    for family in families
    for group, gain in [('A', 160.), ('B', 290.), ('C', 500.)]
    if group != 'C' or family not in (846, 856)
}
ANALOG_PARTS = {
    **{kind: AnalogPart('R', 'R', sensor.stimulus.default, sensor.unit)
       for kind, sensor in SENSORS.items()},
    **{kind: AnalogPart('REGULATOR', 'U', spec[0], 'V')
       for kind, spec in FIXED_REGULATORS.items()},
    'C_ELECTROLYTIC': AnalogPart('C_ELECTROLYTIC', 'C', 2200e-6, 'F'),
    'C_CERAMIC': AnalogPart('C', 'C', 100e-9, 'F'),
    'XFMR_CT': AnalogPart('XFMR_CT', 'T', 120.0, 'V'),
    'LM741': AnalogPart('TL082', 'U', 2e5, 'V/V'),
    'TL081': AnalogPart('TL082', 'U', 2e5, 'V/V'),
    'LM321': AnalogPart('TL082', 'U', 1e5, 'V/V'),
    '2N3904': AnalogPart('BJT_NPN', 'Q', 150.0, 'hFE'),
    'MMBT3904': AnalogPart('BJT_NPN', 'Q', 150.0, 'hFE'),
    '2N3906': AnalogPart('BJT_PNP', 'Q', 120.0, 'hFE'),
    'MMBT3906': AnalogPart('BJT_PNP', 'Q', 120.0, 'hFE'),
    'BC547B': AnalogPart('BJT_NPN', 'Q', 290.0, 'hFE'),
    'BC557B': AnalogPart('BJT_PNP', 'Q', 290.0, 'hFE'),
    **SOT23_BJTS,
    **{kind: AnalogPart('D', 'D', model.saturation_current, 'A')
       for kind, model in DIODE_MODELS.items()},
    **dict.fromkeys(NTC_MODELS, AnalogPart('R', 'RT', 25.0, '°C')),
    '2N7002': AnalogPart('NMOS', 'Q', 0.04, 'A/V²'),
    **dict.fromkeys(RTD_RESISTANCES, AnalogPart('R', 'RT', 25.0, '°C')),
    **dict.fromkeys(VOLTAGE_SENSORS, AnalogPart('TEMP_SENSOR', 'U', 25.0, '°C')),
}


def ntc_resistance(kind: str, temperature: float) -> float:
    nominal, beta = NTC_MODELS[kind]
    cold, hot = TEMPERATURE_RANGES[kind]
    kelvin = 273.15 + max(cold, min(hot, temperature))
    return nominal * exp(beta * (1 / kelvin - 1 / 298.15))


def symbol_type(component_type: str) -> str:
    part = ANALOG_PARTS.get(component_type)
    return part.symbol if part else component_type
