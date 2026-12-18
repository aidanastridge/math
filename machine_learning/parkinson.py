#Imports

import pandas as pd
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor

# Load

test_data = pd.read_csv("data/parkinson/test_data.txt", sep="\t")
train_data = pd.read_csv("data/parkinson/train_data.txt", sep="\t")

print(train_data.describe())