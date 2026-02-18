from core import CANInterface, HILParamInjector, EfficiencyController

with CANInterface() as can:
    injector = HILParamInjector(can)
    eff = EfficiencyController(injector)

    # Enable efficiency
    eff.set_toggle(True)

    # Set lap energy parameters
    eff.set_energy_budget_kwh(0.30)
    eff.set_carry_over_energy_kwh(0.05)

    # Push to VCU
    eff.send_all()

    print("Efficiency parameters injected successfully.")
