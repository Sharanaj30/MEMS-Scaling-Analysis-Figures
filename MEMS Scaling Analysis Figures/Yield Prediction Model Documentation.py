"""
YIELD PREDICTION MODEL (Normal Distribution Assumption)
Formula: Yield = Φ(Z_score) × 100%
where Z_score = Spec_Limit / σ_d
       σ_d = tolerance / √3  (Assuming uniform distribution approximated as normal)
"""

import numpy as np
from scipy.stats import norm

def predict_yield(tolerance_nm, feature_size_nm, spec_limit=0.10):
    """
    Predict manufacturing yield based on tolerance specs
    Args:
        tolerance_nm: Absolute tolerance in nanometers
        feature_size_nm: Feature size in nanometers
        spec_limit: Maximum acceptable relative error (default 0.10 = 10%)
    Returns:
        yield_percentage: Estimated yield %
    """
    relative_error = (tolerance_nm / feature_size_nm) * 100
    sigma = tolerance_nm / np.sqrt(3)
    z_score = (spec_limit * feature_size_nm) / sigma
    yield_pct = norm.cdf(z_score) * 100
    return min(max(yield_pct, 0), 100)

# Validation against table values
test_cases = [
    (5, 100),    # Advanced Lithography
    (50, 500),   # Standard MEMS Fab
    (200, 2000), # Prototype Dry Etch
    (1000, 10000)# Low-Cost Assembly
]

for tol, feat in test_cases:
    y = predict_yield(tol, feat)
    print(f"Tol={tol}nm, Feat={feat}nm → Yield={y:.1f}%")