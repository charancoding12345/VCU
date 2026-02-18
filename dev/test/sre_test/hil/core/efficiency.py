from __future__ import annotations

from typing import TYPE_CHECKING
import struct

if TYPE_CHECKING:
    from .param_injector import HILParamInjector


def _f32_bits(x: float) -> int:
    """Float -> int32 bits for TYPE_FLOAT4 injection."""
    return struct.unpack("<i", struct.pack("<f", float(x)))[0]


class EfficiencyController:
    def __init__(self, injector: "HILParamInjector"):
        self.injector = injector
        self._pending: dict[str, int] = {}

    def set_toggle(self, enabled: bool):
        self._pending["eftog"] = int(bool(enabled))

    def set_energy_budget_kwh(self, kwh: float):
        self._pending["efbudg"] = _f32_bits(kwh)

   # def set_carry_over_energy_kwh(self, kwh: float):
       # self._pending["efcary"] = _f32_bits(kwh)

    def set_finished_lap(self, done: bool):
        self._pending["effin"] = int(bool(done))

    def send_all(self):
        """Sends all pending parameters to VCU via injector"""
        for name, value in self._pending.items():
            self.injector.inject(name, value)
        self._pending.clear()
