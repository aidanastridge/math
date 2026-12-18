#import libraries
import kagglehub
import pandas as pd
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor

# Download latest version
path = kagglehub.dataset_download("nnair25/Alcoholics")

print("Path to dataset files:", path)