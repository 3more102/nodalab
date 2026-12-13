"""Drive native resistor stamps without advancing history on rejected steps."""
import numpy as np

from nodalab.resistive_sensors import SENSORS


class SensorHistory:
    def __init__(self, parts, netlist, nodes, solution, start, saved):
        self.netlist = netlist
        self.parts = parts
        self.nodes = nodes
        self.rows = {}
        self.trial = {}
        self.trial_step = None
        self.samples = {}
        for part in parts:
            drive = part.drive
            state = saved.get(part.name, drive.stimulus(start))
            ohms = drive.ohms(state)
            self.rows[part.name] = netlist.resistor_commands[part.name]
            self.samples[part.name] = [(state, ohms, self.power(part, solution, ohms))]

    def power(self, part, solution, ohms):
        a, b = self.nodes.get(part.n1), self.nodes.get(part.n2)
        v = (solution[a] if a is not None else 0.) - (solution[b] if b is not None else 0.)
        return float(v * v / ohms)

    def prepare(self, time, dt):
        # Newton iterations and the LTE estimate reuse the same proposed state.
        if self.trial_step == (time, dt):
            return
        self.trial_step = (time, dt)
        for part in self.parts:
            name = part.name
            previous, _, watts = self.samples[name][-1]
            state = part.drive.advance(previous, watts, time, dt)
            ohms = part.drive.ohms(state)
            self.netlist.parameters[self.rows[name], 0] = ohms
            self.trial[name] = (state, ohms)

    def accept(self, solution):
        self.trial_step = None
        for part in self.parts:
            state, ohms = self.trial[part.name]
            self.samples[part.name].append((state, ohms, self.power(part, solution, ohms)))

    def traces(self):
        result = {}
        for part in self.parts:
            spec = SENSORS[part.drive.kind]
            state, ohms, watts = np.array(self.samples[part.name]).T
            result[part.name] = dict(state=state, ohms=ohms, watts=watts, unit=spec.unit,
                                     limited=bool(state[-1] > spec.stimulus.maximum))
        return result

    def snapshot(self):
        return {name: values[-1][0] for name, values in self.samples.items()}
