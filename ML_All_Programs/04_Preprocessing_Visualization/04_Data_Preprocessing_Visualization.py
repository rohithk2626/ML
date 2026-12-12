import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler
df=pd.DataFrame({"Name":["Asha","Ravi","Mina","John","Asha"],"Age":[22,25,None,29,22],"Gender":["F","M","F","M","F"],"Salary":[30000,42000,38000,None,30000]})
print("Original:\n",df)
df["Age"]=df["Age"].fillna(df["Age"].median());df["Salary"]=df["Salary"].fillna(df["Salary"].median())
df=df.drop_duplicates().reset_index(drop=True)
out=pd.get_dummies(df,columns=["Gender"],dtype=int)
out[["Age","Salary"]]=MinMaxScaler().fit_transform(out[["Age","Salary"]])
print("Processed:\n",out)
fig,ax=plt.subplots(1,2);df["Age"].plot(kind="hist",ax=ax[0]);df.groupby("Gender")["Salary"].mean().plot(kind="bar",ax=ax[1]);plt.tight_layout();plt.show()
