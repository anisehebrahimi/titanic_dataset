import pandas as pd
import numpy as np
import seaborn as sns

titanic=sns.load_dataset('titanic')
data=pd.DataFrame(titanic)

print(len(data))
data['survived'].value_counts()
data['survived'].value_counts(normalize=True)  
data.groupby("sex")["survived"].mean()

data.groupby("pclass")["survived"].mean()
data.groupby("survived")["age"].mean()
data.groupby(["sex", "pclass"])["survived"].mean()

data["familySize"] = data["sibSp"] + data["parch"]
data.groupby("familySize")["survived"].mean()









