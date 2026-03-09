"""
CAPACITIVE ACTUATOR POWER CALCULATION
Formula: P = ½CV²f
"""

def calc_capacitive_power(capacitance_pF, voltage_V, frequency_kHz):
    """
    Calculate dynamic power consumption
    Returns power in milliwatts
    """
    C_farad = capacitance_pF * 1e-12
    f_hz = frequency_kHz * 1e3
    
    P_watts = 0.5 * C_farad * voltage_V**2 * f_hz
    return round(P_watts * 1000, 3)  # Convert to mW

# Example: Your pilotless actuator specs
P = calc_capacitive_power(capacitance_pF=50, voltage_V=10, frequency_kHz=1)
print(f"Capacitive power at 1 kHz: {P} mW")