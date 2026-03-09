# Python Example: Load and Apply Correlation
import pandas as pd
import numpy as np

data = pd.read_csv('Cd_Re_Correlation.csv')

def get_Cd_from_Re(Re_value):
    """Get discharge coefficient from Reynolds number"""
    if Re_value < 0.1 or Re_value > 1e6:
        raise ValueError("Re must be within valid range [0.1, 1e6]")
    
    # Linear interpolation between nearest points
    idx = np.searchsorted(data['Re'], Re_value)
    if idx == 0:
        return data.loc[0, 'Cd_Predicted']
    elif idx >= len(data):
        return data.loc[-1, 'Cd_Predicted']
    
    x1, x2 = data['Re'].iloc[idx-1], data['Re'].iloc[idx]
    y1, y2 = data['Cd_Predicted'].iloc[idx-1], data['Cd_Predicted'].iloc[idx]
    
    Cd = y1 + (y2 - y1) * (Re_value - x1) / (x2 - x1)
    return round(Cd, 4)

# Test cases
for d_um in [10, 50, 100, 500, 1000]:
    Re = (860 * 10 * d_um*1e-6) / 0.030  # Using rho=860, v=10, mu=0.030
    print(f"d={d_um}μm, Re={Re:.0f}, Cd={get_Cd_from_Re(Re)}")