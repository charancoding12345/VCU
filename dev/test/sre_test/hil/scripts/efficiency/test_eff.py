import time

from core import CANInterface, HILParamInjector, EfficiencyController
from dev.test.sre_test.hil.core.dbc_loader import DBCLoader
from dev.test.sre_test.hil.core.efficiency import EfficiencyMonitor

with CANInterface() as can:
    dbc = DBCLoader("C:\Users\017669691\Documents\VCU\dbcs\10.22.25_SRE_Main.dbc")
    injector = HILParamInjector(can)

    eff = EfficiencyController(injector)
    eff_monitor = EfficiencyMonitor(dbc, can)

    # Enable efficiency
    eff.set_toggle(True)

    # Set lap energy parameters
    eff.set_energy_budget_kwh(0.30)
    #eff.set_carry_over_energy_kwh(0.05)
    eff.set_total_lap_distance_km(0.9)

    # Push to VCU
    eff.send_all()

    print("Efficiency parameters injected successfully.")

    # Monitor VCU response
    for _ in range(100):
        status = eff_monitor.recv(timeout=0.01)
        if status:
            print(f"Efficiency Lap Counter: {status.lap_counter}")
        time.sleep(0.01)

    
