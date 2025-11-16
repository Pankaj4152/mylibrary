# Data Module Documentation

## Overview

The `data` module is designed to facilitate data handling and manipulation within the library. It provides a set of utilities for working with data structures, including support for common operations using `pandas` and `numpy`. This module aims to streamline data processing tasks, making it easier for users to prepare and manage data for machine learning and analysis.

## Purpose

The primary purpose of the `data` module is to offer reusable functions and classes that simplify data manipulation tasks. This includes operations such as loading data, transforming data formats, and performing statistical analyses.

## Classes and Methods

### DataFrameHandler

This class provides methods for handling `pandas` DataFrames.

#### Methods

- **load_csv(filepath: str, **kwargs)**
  - Loads a CSV file into a DataFrame.
  - **Parameters:**
    - `filepath` (str): The path to the CSV file.
    - `**kwargs`: Additional parameters to pass to `pandas.read_csv()`.
  - **Returns:** A `pandas.DataFrame` containing the loaded data.

- **save_to_csv(df: DataFrame, filepath: str, **kwargs)**
  - Saves a DataFrame to a CSV file.
  - **Parameters:**
    - `df` (DataFrame): The DataFrame to save.
    - `filepath` (str): The path where the CSV file will be saved.
    - `**kwargs`: Additional parameters to pass to `pandas.DataFrame.to_csv()`.
  - **Returns:** None.

### ArrayUtils

This class provides utility functions for working with `numpy` arrays.

#### Methods

- **normalize(array: np.ndarray)**
  - Normalizes the input array to a range of [0, 1].
  - **Parameters:**
    - `array` (np.ndarray): The array to normalize.
  - **Returns:** A normalized `numpy` array.

- **reshape(array: np.ndarray, new_shape: tuple)**
  - Reshapes the input array to the specified shape.
  - **Parameters:**
    - `array` (np.ndarray): The array to reshape.
    - `new_shape` (tuple): The desired shape of the array.
  - **Returns:** A reshaped `numpy` array.

## Usage Example

```python
from Library.data.dataframe import DataFrameHandler
from Library.data.array import ArrayUtils

# Load a CSV file
df_handler = DataFrameHandler()
data = df_handler.load_csv('data.csv')

# Normalize a numpy array
array_util = ArrayUtils()
normalized_array = array_util.normalize(data.values)
```

## Conclusion

The `data` module is an essential part of the library, providing powerful tools for data manipulation and analysis. By leveraging the capabilities of `pandas` and `numpy`, users can efficiently handle data in their machine learning workflows.