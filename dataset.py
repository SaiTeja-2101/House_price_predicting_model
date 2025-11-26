"""
Dataset Generator for House Price Prediction
============================================

This module provides utilities to generate synthetic house price datasets
with realistic characteristics and controlled noise levels.

Can be used to:
- Test the least squares algorithm with different data sizes
- Experiment with different noise levels
- Create custom datasets with specific relationships
"""

import numpy as np
from typing import Tuple, Dict

class HousePriceDataset:
    """
    Generates synthetic house price data for regression analysis.
    
    The data follows the model:
        price = a * size + b * age + c + noise
    
    where noise follows a Gaussian distribution.
    """
    
    def __init__(self, seed: int = 42):
        """
        Initialize the dataset generator.
        
        Args:
            seed: Random seed for reproducibility
        """
        np.random.seed(seed)
    
    def generate(self, 
                 n_samples: int = 50,
                 size_range: Tuple[float, float] = (800, 3000),
                 age_range: Tuple[float, float] = (0, 40),
                 true_coefficients: Dict[str, float] = None,
                 noise_std: float = 20000) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
        """
        Generate synthetic house price data.
        
        Args:
            n_samples: Number of houses to generate
            size_range: (min, max) size in square feet
            age_range: (min, max) age in years
            true_coefficients: Dictionary with keys 'a', 'b', 'c' for true model
            noise_std: Standard deviation of Gaussian noise
            
        Returns:
            Tuple of (size, age, price) arrays
        """
        if true_coefficients is None:
            true_coefficients = {
                'a': 150,      # $/sq ft
                'b': -2000,    # $/year (depreciation)
                'c': 50000     # base price
            }
        
        # Generate features
        size = np.random.uniform(size_range[0], size_range[1], n_samples)
        age = np.random.uniform(age_range[0], age_range[1], n_samples)
        
        # Generate prices with noise
        true_price = (true_coefficients['a'] * size + 
                     true_coefficients['b'] * age + 
                     true_coefficients['c'])
        
        noise = np.random.normal(0, noise_std, n_samples)
        price = true_price + noise
        
        return size, age, price
    
    def generate_with_outliers(self,
                               n_samples: int = 50,
                               n_outliers: int = 5,
                               **kwargs) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
        """
        Generate data with some outlier points.
        
        Args:
            n_samples: Total number of samples
            n_outliers: Number of outlier points to inject
            **kwargs: Additional arguments passed to generate()
            
        Returns:
            Tuple of (size, age, price) arrays with outliers
        """
        size, age, price = self.generate(n_samples, **kwargs)
        
        # Add outliers (random extreme prices)
        outlier_indices = np.random.choice(n_samples, n_outliers, replace=False)
        outlier_factor = np.random.uniform(1.5, 2.5, n_outliers)
        price[outlier_indices] *= outlier_factor
        
        return size, age, price
    
    def load_from_csv(self, filepath: str) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
        """
        Load house price data from a CSV file.
        
        Expected CSV format:
            size,age,price
            1500,10,250000
            2000,5,350000
            ...
        
        Args:
            filepath: Path to CSV file
            
        Returns:
            Tuple of (size, age, price) arrays
        """
        data = np.loadtxt(filepath, delimiter=',', skiprows=1)
        size = data[:, 0]
        age = data[:, 1]
        price = data[:, 2]
        
        return size, age, price
    
    def save_to_csv(self, 
                    filepath: str,
                    size: np.ndarray,
                    age: np.ndarray,
                    price: np.ndarray):
        """
        Save dataset to a CSV file.
        
        Args:
            filepath: Output file path
            size: Array of house sizes
            age: Array of house ages
            price: Array of house prices
        """
        data = np.column_stack([size, age, price])
        header = "size,age,price"
        np.savetxt(filepath, data, delimiter=',', header=header, comments='')
        print(f"Dataset saved to {filepath}")


# Example usage
if __name__ == "__main__":
    # Create generator
    generator = HousePriceDataset(seed=42)
    
    # Example 1: Basic dataset
    print("Example 1: Basic Dataset")
    print("-" * 50)
    size, age, price = generator.generate(n_samples=100)
    print(f"Generated {len(size)} samples")
    print(f"Size range: {size.min():.0f} - {size.max():.0f} sq ft")
    print(f"Age range: {age.min():.1f} - {age.max():.1f} years")
    print(f"Price range: ${price.min():,.0f} - ${price.max():,.0f}")
    print()
    
    # Example 2: Custom coefficients with high noise
    print("Example 2: Custom Coefficients + High Noise")
    print("-" * 50)
    custom_coefs = {'a': 200, 'b': -3000, 'c': 100000}
    size, age, price = generator.generate(
        n_samples=50,
        true_coefficients=custom_coefs,
        noise_std=50000
    )
    print(f"True model: price = 200*size - 3000*age + 100000")
    print(f"Noise std: $50,000")
    print(f"Sample prices: ${price[:5]}")
    print()
    
    # Example 3: Dataset with outliers
    print("Example 3: Dataset with Outliers")
    print("-" * 50)
    size, age, price = generator.generate_with_outliers(
        n_samples=50,
        n_outliers=5
    )
    print(f"Generated 50 samples with 5 outliers")
    print(f"Price range: ${price.min():,.0f} - ${price.max():,.0f}")
    print()
    
    # Example 4: Save to CSV
    print("Example 4: Save Dataset to CSV")
    print("-" * 50)
    size, age, price = generator.generate(n_samples=100)
    generator.save_to_csv("house_data.csv", size, age, price)
    print()
    
    # Example 5: Load from CSV
    print("Example 5: Load Dataset from CSV")
    print("-" * 50)
    try:
        size_loaded, age_loaded, price_loaded = generator.load_from_csv("house_data.csv")
        print(f"Loaded {len(size_loaded)} samples from CSV")
        print(f"First 5 sizes: {size_loaded[:5]}")
    except FileNotFoundError:
        print("CSV file not found (run Example 4 first)")
