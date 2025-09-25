import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

titanic=sns.load_dataset('titanic')
data=pd.DataFrame(titanic)
data["familySize"] = data["sibSp"] + data["parch"]
data["alone"] = data["familySize"] == 0
data["Fare_bin"] = pd.qcut(data["Fare"], 4) 