import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

print("================================")
print("     ATMOSYNC PROJECT STARTED")
print("================================")

print("Pandas Version:", pd.__version__)
print("NumPy Version:", np.__version__)

temperature = [25, 28, 30, 32, 29]

average = np.mean(temperature)

print("Temperature Data:", temperature)
print("Average Temperature:", average)

print("All Libraries Imported Successfully!")
print("Environment Setup Completed!")
