import struct
from sre_test.hil.core.efficiency import EfficiencyController


def _f32_bits(x: float) -> int:
    return struct.unpack("<i", struct.pack("<f", float(x)))[0]


class _FakeInjector:
    def __init__(self):
        self.calls = []

    def inject(self, name, value):
        self.calls.append((name, value))


def test_efficiency_controller_injects_expected_params():
    inj = _FakeInjector()
    eff = EfficiencyController(inj)

    eff.set_toggle(True)
    eff.set_energy_budget_kwh(0.30)
    eff.set_carry_over_energy_kwh(0.05)
    eff.set_finished_lap(False)

    eff.send_all()

    assert ("eftog", 1) in inj.calls
    assert ("efbudg", _f32_bits(0.30)) in inj.calls
    assert ("efcary", _f32_bits(0.05)) in inj.calls
    assert ("effin", 0) in inj.calls
