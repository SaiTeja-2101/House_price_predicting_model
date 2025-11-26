# Linear Algebra Project: House Price Prediction
## Quick Start Guide

---

## ⚡ Getting Started in 3 Steps

### Step 1: Install Dependencies
Open PowerShell and run:
```powershell
cd "c:\Users\saite\OneDrive\Desktop\LA project"
pip install -r requirements.txt
```

### Step 2: Run the Program
```powershell
python house_price_predictor.py
```

### Step 3: View Results
- Check the console output for coefficients and metrics
- View the generated `house_price_prediction.png` file
- Read through the detailed explanations

---

## 📚 Project Files Overview

| File | Purpose |
|------|---------|
| `house_price_predictor.py` | **Main program** - Run this! |
| `README.md` | Comprehensive project documentation |
| `MATH_THEORY.md` | Mathematical derivations and proofs |
| `dataset.py` | Dataset generation utilities |
| `requirements.txt` | Python dependencies |
| `QUICKSTART.md` | This file |

---

## 🎯 What This Project Demonstrates

### Linear Algebra Concepts
✅ **Least Squares Solution**: Computing x̂ = (AᵀA)⁻¹Aᵀb  
✅ **Normal Equations**: AᵀAx = Aᵀb  
✅ **Orthogonal Projection**: Projecting b onto Col(A)  
✅ **Column Space**: Understanding Col(A)  
✅ **Residuals**: Computing and verifying r ⊥ Col(A)  

### Programming Skills
✅ NumPy matrix operations  
✅ Matplotlib 3D visualization  
✅ Data generation and analysis  
✅ Error metric computation (MSE, RMSE, R²)  

---

## 🔍 Understanding the Output

### Console Output Structure

```
1. DATASET GENERATION
   └─> Shows size, age, price ranges

2. MATRIX FORMULATION
   └─> Displays A matrix shape and first rows

3. LEAST SQUARES SOLUTION
   └─> Computes (AᵀA)⁻¹Aᵀb
   └─> Prints coefficients a, b, c

4. FIT QUALITY ANALYSIS
   └─> Verifies AᵀR ≈ 0 (orthogonality)
   └─> Reports MSE, RMSE, R²

5. GEOMETRIC INTERPRETATION
   └─> Explains projection onto Col(A)
   └─> Shows norms ||b||, ||Ax||, ||r||

6. 3D VISUALIZATION
   └─> Creates house_price_prediction.png

7. EXAMPLE PREDICTIONS
   └─> Uses model to predict new house prices
```

### Key Metrics to Check

| Metric | What It Means | Good Value |
|--------|---------------|------------|
| **R²** | Model fit quality | > 0.9 |
| **RMSE** | Average prediction error | Low relative to price range |
| **‖AᵀR‖** | Orthogonality verification | ≈ 0 (< 0.001) |

---

## 📊 Interpreting Results

### The Coefficients

```
price = a × size + b × age + c
```

- **a (size coefficient)**: Price increase per square foot
  - Example: a = 150 means +$150 per sq ft
  
- **b (age coefficient)**: Price change per year of age
  - Example: b = -2000 means -$2,000 per year (depreciation)
  
- **c (intercept)**: Base price
  - Example: c = 50000 means $50,000 base value

### The Visualization

**Left Plot**: Shows the actual data points and best-fit plane
- Points close to plane = good predictions
- Plane orientation shows relationship trends

**Right Plot**: Shows residuals (errors)
- Gray lines = prediction errors
- Blue circles = actual prices
- Red triangles = predicted prices

---

## 🧪 Experimenting with the Project

### Try Different Dataset Sizes
Edit line 32 in `house_price_predictor.py`:
```python
n_samples = 100  # Try 20, 50, 100, 200
```

### Add More Noise
Edit line 47:
```python
noise = np.random.normal(0, 50000, n_samples)  # Increase 20000 to 50000
```

### Use Custom Data
Modify the dataset.py module or create your own CSV file:
```python
from dataset import HousePriceDataset
generator = HousePriceDataset()
size, age, price = generator.generate(n_samples=100)
```

---

## 🎓 Learning Path

### Beginner
1. Run the program and observe output
2. Read README.md for high-level understanding
3. Identify the three coefficients (a, b, c)
4. Understand what R² measures

### Intermediate
1. Read MATH_THEORY.md for derivations
2. Trace through the code step-by-step
3. Modify noise levels and observe R² changes
4. Verify orthogonality condition manually

### Advanced
1. Implement your own least squares solver
2. Add a third feature (e.g., number of bedrooms)
3. Compare with NumPy's built-in `np.linalg.lstsq`
4. Extend to ridge regression (regularization)

---

## 🐛 Common Issues

### Import Error
```
ModuleNotFoundError: No module named 'numpy'
```
**Fix**: Run `pip install -r requirements.txt`

### Plot Doesn't Show
**Fix**: Image is saved as `house_price_prediction.png` even if window doesn't open

### Singular Matrix Error
**Fix**: Ensure dataset has variation in both size and age

---

## 💡 Key Takeaways

After completing this project, you should understand:

1. **Why Least Squares?**
   - Real data rarely satisfies Ax = b exactly
   - We find the best approximate solution

2. **What is AᵀA?**
   - It's the key to solving normal equations
   - Must be invertible (full column rank)

3. **Geometric Meaning**
   - Ax̂ is the projection of b onto Col(A)
   - Residual r is perpendicular to Col(A)
   - This minimizes ||r||²

4. **Real-World Application**
   - Linear regression is everywhere!
   - House prices, stock prediction, ML models

---

## 📞 Next Steps

✅ **Run the program** - See it in action  
✅ **Read the theory** - MATH_THEORY.md  
✅ **Experiment** - Change parameters  
✅ **Apply** - Use on your own datasets  

---

## 🎯 Project Objectives Checklist

- [ ] Successfully run `house_price_predictor.py`
- [ ] Understand the three coefficients (a, b, c)
- [ ] Explain what R² = 0.96 means
- [ ] Verify AᵀR ≈ 0 condition
- [ ] Interpret the 3D visualization
- [ ] Explain column space projection geometrically
- [ ] Derive normal equations AᵀAx = Aᵀb
- [ ] Modify dataset and observe result changes

---

**Ready to start? Run the program now!** 🚀

```powershell
python house_price_predictor.py
```

---

*For detailed documentation, see README.md and MATH_THEORY.md*
