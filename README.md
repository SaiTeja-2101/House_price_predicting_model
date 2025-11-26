# House Price Prediction Using 3D Least Squares

A comprehensive Linear Algebra project demonstrating how to predict house prices using least squares regression with two features: **size** and **age**.

![Project Banner](https://img.shields.io/badge/Linear_Algebra-Project-blue) ![Python](https://img.shields.io/badge/Python-3.8+-green) ![NumPy](https://img.shields.io/badge/NumPy-Required-orange) ![Matplotlib](https://img.shields.io/badge/Matplotlib-3D-red)

---

## 📋 Table of Contents
- [Overview](#overview)
- [Mathematical Background](#mathematical-background)
- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Output Explanation](#output-explanation)
- [Project Structure](#project-structure)
- [Key Concepts](#key-concepts)
- [Results Interpretation](#results-interpretation)

---

## 🎯 Overview

This project demonstrates a **real-world application of Linear Algebra** by predicting house prices based on:
1. **Size** (square feet)
2. **Age** (years)

### Problem Statement
Given historical house data, find the best-fit 3D plane that relates size and age to price.

### Solution Approach
Use **Least Squares** to compute the optimal linear relationship:
```
price = a × size + b × age + c
```

### Why This Matters
- **Real Estate**: Estimate property values
- **Linear Algebra**: Understand projection onto column space
- **Data Science**: Foundation for linear regression

---

## 📐 Mathematical Background

### The Model
We fit a 3D plane to data points `(size, age, price)`:

```
price ≈ a·size + b·age + c
```

### Matrix Formulation
In matrix form: **Ax ≈ b**

```
┌                  ┐   ┌   ┐     ┌        ┐
│ size₁  age₁  1  │   │ a │     │ price₁ │
│ size₂  age₂  1  │ × │ b │  ≈  │ price₂ │
│  ⋮      ⋮     ⋮  │   │ c │     │   ⋮    │
│ sizeₙ  ageₙ  1  │   └   ┘     │ priceₙ │
└                  ┘             └        ┘
```

### Least Squares Solution
Minimize ||Ax - b||² by solving:

```
x̂ = (AᵀA)⁻¹ Aᵀb
```

### Geometric Interpretation
- **Col(A)**: Column space of A (all possible predictions)
- **b**: Actual price vector (usually NOT in Col(A) due to noise)
- **Ax̂**: Orthogonal projection of b onto Col(A)
- **r = b - Ax̂**: Residual vector, perpendicular to Col(A)

**Key Property**: `AᵀA` ensures residuals are orthogonal to the column space!

For detailed mathematical derivation, see [MATH_THEORY.md](MATH_THEORY.md).

---

## ✨ Features

✅ **Dataset Generation**: Creates synthetic house data with realistic noise  
✅ **Least Squares Solver**: Implements (AᵀA)⁻¹Aᵀb from scratch  
✅ **Geometric Validation**: Verifies orthogonality condition Aᵀr ≈ 0  
✅ **3D Visualization**: 
   - Scatter plot of actual data
   - Best-fit plane
   - Residual vectors (error lines)  
✅ **Error Metrics**: MSE, RMSE, R²  
✅ **Educational Comments**: Explains every step  
✅ **Example Predictions**: Predicts prices for new houses  

---

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone/Download Project
```powershell
cd "c:\Users\saite\OneDrive\Desktop\LA project"
```

### Step 2: Install Dependencies
```powershell
pip install -r requirements.txt
```

This installs:
- `numpy` - Matrix operations and linear algebra
- `matplotlib` - 3D plotting and visualization

---

## 💻 Usage

### Run the Main Program
```powershell
python house_price_predictor.py
```

### What Happens
1. **Generates** 50 synthetic house data points
2. **Constructs** the matrix system Ax ≈ b
3. **Solves** for coefficients using (AᵀA)⁻¹Aᵀb
4. **Validates** orthogonality of residuals
5. **Computes** error metrics (MSE, RMSE, R²)
6. **Creates** 3D visualizations
7. **Displays** example predictions

### Expected Runtime
< 2 seconds (includes plot generation)

---

## 📊 Output Explanation

### Console Output

#### 1. Dataset Information
```
Generated 50 house data points
Size range: 800 - 3000 sq ft
Age range: 0.0 - 40.0 years
Price range: $150,000 - $600,000
```

#### 2. Least Squares Solution
```
SOLUTION FOUND!
  a (size coefficient):     150.23
  b (age coefficient):    -1998.45
  c (intercept):          49876.32

Regression equation:
  price = 150.23 × size + (-1998.45) × age + 49876.32
```

**Interpretation**:
- Each additional sq ft adds ~$150 to price
- Each additional year of age reduces price by ~$2,000
- Base price (new, 0 sq ft house) is ~$50,000

#### 3. Orthogonality Verification
```
Verifying orthogonality condition (A^T r should be ≈ 0):
  A^T r = [1.23e-09  -4.56e-10  2.78e-09]
  ||A^T r|| = 0.000000
```
✅ Confirms residuals are perpendicular to Col(A)

#### 4. Error Metrics
```
Mean Squared Error (MSE):  $401,234,567
Root Mean Squared Error:   $20,031
R² (coefficient of determination): 0.9876
```

**Interpretation**:
- RMSE: Average prediction error is ~$20,000
- R²: Model explains 98.76% of variance (excellent fit!)

#### 5. Example Predictions
```
Medium, 5-year-old house:
  Size: 2000 sq ft, Age: 5 years
  Predicted Price: $340,153.67
```

### Visualization Output

The program creates `house_price_prediction.png` with two panels:

#### Left Panel: 3D Scatter + Best-Fit Plane
- **Blue/Yellow dots**: Actual house data (colored by price)
- **Red plane**: Best-fit plane from least squares
- Shows how the plane approximates the data

#### Right Panel: Residuals Visualization
- **Blue circles**: Actual prices
- **Red triangles**: Predicted prices (on the plane)
- **Gray lines**: Residuals (vertical distance = error)
- Demonstrates orthogonal projection concept

---

## 📁 Project Structure

```
LA project/
│
├── house_price_predictor.py   # Main program (run this!)
├── requirements.txt            # Python dependencies
├── MATH_THEORY.md             # Detailed mathematical derivation
├── README.md                  # This file
└── house_price_prediction.png # Generated visualization (after running)
```

---

## 🔑 Key Concepts

### 1. Overdetermined System
- More equations (n = 50 houses) than unknowns (3 coefficients)
- No exact solution exists
- Least squares finds the **best approximate solution**

### 2. Normal Equations
```
AᵀAx = Aᵀb
```
- Derived by setting gradient of ||Ax - b||² to zero
- Ensures residual r is orthogonal to Col(A)

### 3. Projection Matrix
```
P = A(AᵀA)⁻¹Aᵀ
```
- `Pb` projects any vector onto Col(A)
- In our case: `Pb = Ax̂` (predicted prices)

### 4. Column Space
- Col(A) = span of columns of A
- Represents all possible predictions from our model
- 3D subspace of R⁵⁰ (if we have 50 data points)

### 5. Orthogonal Decomposition
```
b = Ax̂ + r
  = (projection onto Col(A)) + (orthogonal component)
```

---

## 📈 Results Interpretation

### Good Fit Indicators
✅ **High R²** (> 0.9): Model explains most variance  
✅ **Low RMSE** relative to price range  
✅ **Small ||Aᵀr||**: Orthogonality condition satisfied  
✅ **Coefficients make sense**:
   - Positive `a`: Larger houses cost more
   - Negative `b`: Older houses cost less

### Visual Checks
✅ Data points cluster near the plane  
✅ Residuals appear random (no pattern)  
✅ Plane orientation matches data trend  

### Understanding Residuals
- **Residual = Actual Price - Predicted Price**
- Positive residual: House sold for MORE than predicted
- Negative residual: House sold for LESS than predicted
- Noise in data (location, condition, etc.) causes residuals

---

## 🎓 Learning Objectives

After completing this project, you should understand:

1. ✅ How to formulate a real problem as Ax ≈ b
2. ✅ Why least squares minimizes squared error
3. ✅ The geometric meaning of orthogonal projection
4. ✅ How to compute (AᵀA)⁻¹Aᵀb
5. ✅ What the column space represents
6. ✅ Why residuals are perpendicular to Col(A)
7. ✅ How to validate a least squares solution
8. ✅ Real-world applications of linear algebra

---

## 🔧 Customization

### Change Dataset Size
In `house_price_predictor.py`, line 32:
```python
n_samples = 100  # Change from 50 to 100
```

### Adjust True Coefficients
Lines 41-43:
```python
true_a = 200      # Increase price per sq ft
true_b = -3000    # Stronger age effect
true_c = 100000   # Higher base price
```

### Modify Noise Level
Line 47:
```python
noise = np.random.normal(0, 50000, n_samples)  # More noise
```

### Change Visualization Angle
Lines 181 and 204:
```python
ax.view_init(elev=30, azim=60)  # Different viewing angle
```

---

## 🐛 Troubleshooting

### Import Errors
```
ModuleNotFoundError: No module named 'numpy'
```
**Solution**: Run `pip install -r requirements.txt`

### Matrix Singularity
```
LinAlgError: Singular matrix
```
**Solution**: Ensure data has variation in both size and age

### Plot Not Showing
- Check if matplotlib backend is configured
- Image is saved as `house_price_prediction.png` even if window doesn't open

---

## 📚 References

- **Strang, Gilbert.** *Introduction to Linear Algebra* (5th Edition)
- **Lay, David.** *Linear Algebra and Its Applications*
- NumPy Documentation: [Linear Algebra](https://numpy.org/doc/stable/reference/routines.linalg.html)
- Matplotlib Documentation: [3D Plotting](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html)

---

## 📝 License

This project is created for educational purposes. Feel free to use and modify for learning!

---

## 👤 Author

**Linear Algebra Student Project**  
Created: November 21, 2025

---

## 🎉 Acknowledgments

Special thanks to:
- Linear algebra textbooks that made this concept clear
- NumPy and Matplotlib for excellent Python libraries
- The mathematical elegance of orthogonal projections

---

**Happy Learning! 🚀📐**

*For questions or improvements, feel free to experiment with the code!*
