# Mathematical Theory: Least Squares for House Price Prediction

## Table of Contents
1. [Problem Setup](#problem-setup)
2. [Mathematical Formulation](#mathematical-formulation)
3. [Derivation of Least Squares Solution](#derivation-of-least-squares-solution)
4. [Geometric Interpretation](#geometric-interpretation)
5. [Why This Works](#why-this-works)
6. [Projection onto Column Space](#projection-onto-column-space)

---

## Problem Setup

### Real-World Problem
We want to predict house prices based on:
- **Feature 1**: Size of house (square feet)
- **Feature 2**: Age of house (years)

### Linear Model Assumption
We assume the relationship is approximately linear:

```
price ≈ a × size + b × age + c
```

where:
- `a` = coefficient for size ($/sq ft)
- `b` = coefficient for age ($/year)
- `c` = base price (intercept)

---

## Mathematical Formulation

### Matrix Form: Ax ≈ b

Given n data points, we can write:

```
┌                    ┐   ┌   ┐     ┌        ┐
│ size₁  age₁   1   │   │ a │     │ price₁ │
│ size₂  age₂   1   │   │ b │  ≈  │ price₂ │
│   ⋮      ⋮     ⋮   │ × │ c │     │   ⋮    │
│ sizeₙ  ageₙ   1   │   └   ┘     │ priceₙ │
└                    ┘             └        ┘
       A (n×3)        x (3×1)         b (n×1)
```

### Why "≈" and not "="?
Real-world data has **noise** and doesn't follow a perfect linear relationship.
- The price vector `b` does NOT lie exactly in the column space of `A`
- We seek the **best approximation** in Col(A)

---

## Derivation of Least Squares Solution

### Objective
Minimize the squared error:

$$
f(x) = \|Ax - b\|^2 = \|r\|^2
$$

where `r = Ax - b` is the residual vector.

### Step-by-Step Derivation

#### Step 1: Expand the Norm
$$
f(x) = (Ax - b)^T (Ax - b)
$$

$$
= x^T A^T A x - 2b^T A x + b^T b
$$

#### Step 2: Take the Gradient
$$
\nabla f(x) = 2A^T A x - 2A^T b
$$

#### Step 3: Set Gradient to Zero (Critical Point)
$$
2A^T A x - 2A^T b = 0
$$

$$
A^T A x = A^T b
$$

This is called the **Normal Equation**.

#### Step 4: Solve for x
$$
x = (A^T A)^{-1} A^T b
$$

### Key Assumptions
- `A` has **full column rank** (rank = 3)
- This ensures `A^T A` is invertible

---

## Geometric Interpretation

### The Column Space Perspective

Consider the columns of A:
```
     ┌        ┐       ┌       ┐       ┌   ┐
     │ size₁  │       │ age₁  │       │ 1 │
a₁ = │ size₂  │  a₂ = │ age₂  │  a₃ = │ 1 │
     │   ⋮    │       │   ⋮   │       │ ⋮ │
     │ sizeₙ  │       │ ageₙ  │       │ 1 │
     └        ┘       └       ┘       └   ┘
```

The column space Col(A) is:
```
Col(A) = { x₁a₁ + x₂a₂ + x₃a₃ : x₁, x₂, x₃ ∈ ℝ }
```

This is a **3-dimensional subspace** of ℝⁿ.

### The Projection Problem

**Key Insight**: The price vector `b` typically does NOT lie in Col(A) due to noise.

**Solution**: Find the point in Col(A) that is **closest** to `b`.

This point is `Ax̂`, where `x̂` is the least squares solution.

### Orthogonality Condition

The residual `r = b - Ax̂` must be **perpendicular** to Col(A):

$$
A^T r = A^T (b - Ax̂) = 0
$$

This gives us the normal equation:
$$
A^T A x̂ = A^T b
$$

---

## Why This Works

### Visual Analogy (2D to 3D)

Imagine you're standing above a flat table (the plane Col(A)), and there's a ball floating in the air (the point b).

- **Goal**: Find the point on the table closest to the ball
- **Solution**: Drop a perpendicular line from the ball to the table
- **Result**: The point where the line hits the table is `Ax̂`

### Mathematical Proof

For any other point `Ax` in Col(A):
```
‖b - Ax‖² = ‖(b - Ax̂) + (Ax̂ - Ax)‖²
         = ‖r‖² + ‖Ax̂ - Ax‖²  (by Pythagorean theorem, since r ⊥ Col(A))
         ≥ ‖r‖²
```

Thus, `Ax̂` minimizes the distance.

---

## Projection onto Column Space

### The Projection Matrix

The projection of `b` onto Col(A) is:
$$
\text{proj}_{Col(A)} b = Ax̂ = A(A^T A)^{-1} A^T b
$$

Define the **projection matrix**:
$$
P = A(A^T A)^{-1} A^T
$$

Properties:
- `P² = P` (idempotent)
- `P^T = P` (symmetric)
- `Pb` gives the projection of `b` onto Col(A)

### Decomposition of b

Every vector `b` can be uniquely decomposed:
```
b = Ax̂ + r
  = (component in Col(A)) + (component orthogonal to Col(A))
```

where:
- `Ax̂ ∈ Col(A)` (the prediction)
- `r ⊥ Col(A)` (the residual/error)

---

## Summary: The Big Picture

### What We're Computing
1. **Input**: Data points (size, age, price)
2. **Model**: price = a·size + b·age + c
3. **System**: Ax ≈ b (overdetermined system)
4. **Solution**: x̂ = (A^T A)^{-1} A^T b
5. **Interpretation**: x̂ gives coefficients a, b, c

### Why It's "Least Squares"
- We minimize the **sum of squared residuals**: ∑(priceᵢ - price_predᵢ)²
- Geometrically: We find the **orthogonal projection** onto Col(A)
- Result: Best linear fit in the sense of minimizing squared error

### Connection to Linear Algebra Concepts
| Concept | Meaning in This Project |
|---------|-------------------------|
| **Col(A)** | All possible price predictions from linear model |
| **b** | Actual price data (with noise) |
| **Ax̂** | Best approximation of prices in our model |
| **r = b - Ax̂** | Prediction errors (residuals) |
| **A^T r = 0** | Residuals are perpendicular to all model predictions |
| **‖r‖²** | Total squared error we're minimizing |

---

## Further Reading

- **Strang, G.** *Introduction to Linear Algebra* (Chapter on Least Squares)
- **Lay, D.** *Linear Algebra and Its Applications* (Section on Orthogonal Projections)
- **Wikipedia**: [Ordinary Least Squares](https://en.wikipedia.org/wiki/Ordinary_least_squares)

---

*This document provides the mathematical foundation for the house price prediction program.*
