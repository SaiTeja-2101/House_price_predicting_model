"""
House Price Prediction Using 3D Least Squares Plane
====================================================

This program demonstrates how Linear Algebra (specifically least squares)
is used to predict house prices based on two features:
    1. Size of house (square feet)
    2. Age of house (years)

Mathematical Framework:
    We model price as: price = a*size + b*age + c
    
    In matrix form: Ax ≈ b, where:
        A = [size_1  age_1  1]     x = [a]     b = [price_1]
            [size_2  age_2  1]         [b]         [price_2]
            [  ...    ...   ...]       [c]         [  ...  ]
            [size_n  age_n  1]                     [price_n]
    
    Least Squares Solution:
        x = (A^T A)^(-1) A^T b
    
    Geometric Interpretation:
        - The price vector b rarely lies in Col(A) (the column space)
        - Ax is the orthogonal projection of b onto Col(A)
        - Residual r = b - Ax is perpendicular to Col(A)
        - This minimizes ||r||² = ||b - Ax||²
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Set random seed for reproducibility
np.random.seed(42)

# Enable interactive plotting features
plt.rcParams['figure.max_open_warning'] = 50

# ============================================================================
# STEP 1: CREATE DATASET
# ============================================================================
print("=" * 70)
print("HOUSE PRICE PREDICTION - 3D LEAST SQUARES PLANE")
print("=" * 70)
print()

# Generate synthetic house data
n_samples = 50

# Size: between 800 and 3000 sq ft
size = np.random.uniform(800, 3000, n_samples)

# Age: between 0 and 40 years
age = np.random.uniform(0, 40, n_samples)

# True relationship with noise
# True model: price = 150*size - 2000*age + 50000 + noise
true_a = 150      # coefficient for size
true_b = -2000    # coefficient for age (older houses are cheaper)
true_c = 50000    # base price

# Generate prices with Gaussian noise
noise = np.random.normal(0, 20000, n_samples)
price = true_a * size + true_b * age + true_c + noise

print(f"Generated {n_samples} house data points")
print(f"Size range: {size.min():.0f} - {size.max():.0f} sq ft")
print(f"Age range: {age.min():.1f} - {age.max():.1f} years")
print(f"Price range: ${price.min():.0f} - ${price.max():.0f}")
print()

# ============================================================================
# STEP 2: FORMULATE LEAST SQUARES SYSTEM
# ============================================================================
print("=" * 70)
print("FORMULATING LEAST SQUARES SYSTEM")
print("=" * 70)
print()
print("Matrix equation: Ax ≈ b")
print()
print("where:")
print("  A = n×3 matrix with columns [size, age, ones]")
print("  x = [a, b, c]^T (coefficients to find)")
print("  b = price vector")
print()

# Construct matrix A
# Each row is [size_i, age_i, 1]
A = np.column_stack([size, age, np.ones(n_samples)])
b = price

print(f"A shape: {A.shape}")
print(f"b shape: {b.shape}")
print()
print("First 5 rows of A:")
print(A[:5])
print()

# ============================================================================
# STEP 3: SOLVE LEAST SQUARES PROBLEM
# ============================================================================
print("=" * 70)
print("COMPUTING LEAST SQUARES SOLUTION")
print("=" * 70)
print()
print("Using the normal equations:")
print("  A^T A x = A^T b")
print("  x = (A^T A)^(-1) A^T b")
print()

# Compute A^T A
ATA = A.T @ A
print("Computing A^T A...")
print(f"  Shape: {ATA.shape} (should be 3×3)")
print()

# Compute A^T b
ATb = A.T @ b
print("Computing A^T b...")
print(f"  Shape: {ATb.shape} (should be 3×1)")
print()

# Solve for x
# x = inv(A^T A) @ A^T b
ATA_inv = np.linalg.inv(ATA)
x = ATA_inv @ ATb

a, b_coef, c = x

print("SOLUTION FOUND!")
print(f"  a (size coefficient):  {a:>10.2f}")
print(f"  b (age coefficient):   {b_coef:>10.2f}")
print(f"  c (intercept):         {c:>10.2f}")
print()
print("Regression equation:")
print(f"  price = {a:.2f} × size + ({b_coef:.2f}) × age + {c:.2f}")
print()

print("True coefficients (used to generate data):")
print(f"  True a: {true_a}")
print(f"  True b: {true_b}")
print(f"  True c: {true_c}")
print()

# ============================================================================
# STEP 4: COMPUTE PREDICTIONS AND RESIDUALS
# ============================================================================
print("=" * 70)
print("ANALYZING FIT QUALITY")
print("=" * 70)
print()

# Predicted prices
price_pred = A @ x

# Residuals: r = b - Ax
residuals = b - price_pred

# Verify orthogonality: A^T r should be ≈ 0
ATr = A.T @ residuals
print("Verifying orthogonality condition (A^T r should be ≈ 0):")
print(f"  A^T r = {ATr}")
print(f"  ||A^T r|| = {np.linalg.norm(ATr):.6f}")
print()

# Compute error metrics
mse = np.mean(residuals**2)
rmse = np.sqrt(mse)
r_squared = 1 - (np.sum(residuals**2) / np.sum((price - price.mean())**2))

# Compute additional advanced metrics
variance_explained = r_squared * 100
adjusted_r2 = 1 - (1 - r_squared) * (n_samples - 1) / (n_samples - 3)
mae = np.mean(np.abs(residuals))  # Mean Absolute Error
max_error = np.max(np.abs(residuals))

# Compute leverage (hat matrix diagonal)
H = A @ np.linalg.inv(A.T @ A) @ A.T
leverage = np.diag(H)
high_leverage_threshold = 2 * 3 / n_samples  # 2p/n rule
high_leverage_points = np.sum(leverage > high_leverage_threshold)

# Standardized residuals
std_residuals = residuals / np.std(residuals)
outliers = np.sum(np.abs(std_residuals) > 2)  # Points > 2 std devs

print("Error Metrics:")
print(f"  Mean Squared Error (MSE):  ${mse:,.0f}")
print(f"  Root Mean Squared Error:   ${rmse:,.0f}")
print(f"  Mean Absolute Error (MAE): ${mae:,.0f}")
print(f"  Maximum Error:             ${max_error:,.0f}")
print(f"  R² (coefficient of determination): {r_squared:.4f}")
print(f"  Adjusted R²:               {adjusted_r2:.4f}")
print(f"  Variance Explained:        {variance_explained:.2f}%")
print(f"  High Leverage Points:      {high_leverage_points}/{n_samples}")
print(f"  Potential Outliers (|z|>2): {outliers}/{n_samples}")
print()

# ============================================================================
# STEP 5: GEOMETRIC INTERPRETATION
# ============================================================================
print("=" * 70)
print("GEOMETRIC INTERPRETATION")
print("=" * 70)
print()
print("Column Space Projection:")
print("  • The price vector b is a point in R^n (n-dimensional space)")
print("  • Col(A) is a 3-dimensional subspace of R^n")
print("  • b typically does NOT lie in Col(A) (due to noise)")
print("  • Ax is the orthogonal projection of b onto Col(A)")
print("  • Residual r = b - Ax is perpendicular to Col(A)")
print("  • This minimizes ||r||² among all vectors in Col(A)")
print()
print(f"  ||b|| (norm of actual prices):     ${np.linalg.norm(b):,.0f}")
print(f"  ||Ax|| (norm of predicted prices): ${np.linalg.norm(price_pred):,.0f}")
print(f"  ||r|| (norm of residuals):         ${np.linalg.norm(residuals):,.0f}")
print()

# ============================================================================
# STEP 6: VISUALIZATION
# ============================================================================
print("=" * 70)
print("CREATING 3D VISUALIZATION")
print("=" * 70)
print()

fig = plt.figure(figsize=(14, 6))

# ---- Plot 1: 3D Scatter + Best-Fit Plane ----
ax1 = fig.add_subplot(121, projection='3d')

# Scatter plot of actual data
scatter = ax1.scatter(size, age, price, c=price, cmap='viridis', 
                     marker='o', s=50, alpha=0.7, edgecolors='k', linewidth=0.5)

# Create mesh for the plane
size_range = np.linspace(size.min(), size.max(), 20)
age_range = np.linspace(age.min(), age.max(), 20)
size_mesh, age_mesh = np.meshgrid(size_range, age_range)

# Compute price on the plane: price = a*size + b*age + c
price_mesh = a * size_mesh + b_coef * age_mesh + c

# Plot the plane
ax1.plot_surface(size_mesh, age_mesh, price_mesh, alpha=0.3, 
                color='red', edgecolor='none')

ax1.set_xlabel('Size (sq ft)', fontsize=10, labelpad=10)
ax1.set_ylabel('Age (years)', fontsize=10, labelpad=10)
ax1.set_zlabel('Price ($)', fontsize=10, labelpad=10)
ax1.set_title('3D Least Squares Plane\nActual Data vs Best-Fit Plane', 
             fontsize=12, fontweight='bold')
ax1.view_init(elev=20, azim=45)

# Add colorbar
cbar = plt.colorbar(scatter, ax=ax1, shrink=0.5, aspect=5)
cbar.set_label('Price ($)', rotation=270, labelpad=15)

# ---- Plot 2: Residuals Visualization ----
ax2 = fig.add_subplot(122, projection='3d')

# Plot actual data
ax2.scatter(size, age, price, c='blue', marker='o', s=50, 
           alpha=0.6, label='Actual Price', edgecolors='k', linewidth=0.5)

# Plot predicted data (on the plane)
ax2.scatter(size, age, price_pred, c='red', marker='^', s=50, 
           alpha=0.6, label='Predicted Price')

# Draw residual lines (connecting actual to predicted)
for i in range(n_samples):
    ax2.plot([size[i], size[i]], [age[i], age[i]], 
            [price[i], price_pred[i]], 'gray', alpha=0.3, linewidth=0.5)

ax2.set_xlabel('Size (sq ft)', fontsize=10, labelpad=10)
ax2.set_ylabel('Age (years)', fontsize=10, labelpad=10)
ax2.set_zlabel('Price ($)', fontsize=10, labelpad=10)
ax2.set_title('Residuals: Perpendicular to Plane\n(Gray lines show errors)', 
             fontsize=12, fontweight='bold')
ax2.view_init(elev=20, azim=45)
ax2.legend(loc='upper left', fontsize=8)

plt.tight_layout()
plt.savefig('house_price_prediction.png', dpi=150, bbox_inches='tight')
print("✓ Visualization saved as 'house_price_prediction.png'")
print("✓ Displaying plot window...")
plt.show()

# ============================================================================
# STEP 7: EXAMPLE PREDICTIONS
# ============================================================================
print()
print("=" * 70)
print("EXAMPLE PREDICTIONS")
print("=" * 70)
print()

# Example houses
examples = [
    {"size": 1500, "age": 10, "name": "Small, 10-year-old house"},
    {"size": 2000, "age": 5, "name": "Medium, 5-year-old house"},
    {"size": 2500, "age": 20, "name": "Large, 20-year-old house"},
    {"size": 3000, "age": 0, "name": "Brand new luxury house"},
]

for ex in examples:
    predicted_price = a * ex["size"] + b_coef * ex["age"] + c
    print(f"{ex['name']}:")
    print(f"  Size: {ex['size']} sq ft, Age: {ex['age']} years")
    print(f"  Predicted Price: ${predicted_price:,.2f}")
    print()

print("=" * 70)
print("PROJECT COMPLETE!")
print("=" * 70)
