import pandas as pd

crime = pd.read_csv("crime.csv")
violentCrimesPerPop = crime["ViolentCrimesPerPop"]

print(f"Mean:{violentCrimesPerPop.mean()}") # Mean > Median means that the distribution is right-skewed
print(f"Median:{violentCrimesPerPop.median()}")# Median is less affected by extreme values as it ignores them completely, whereas mean takes all the values including the outliers.
print(f"Standard Deviation:{violentCrimesPerPop.std()}")
print(f"Min:{violentCrimesPerPop.min()}")
print(f"Max:{violentCrimesPerPop.max()}")
