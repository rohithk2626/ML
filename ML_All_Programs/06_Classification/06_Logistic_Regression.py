from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score,classification_report
d=load_iris();a,b,c,e=train_test_split(d.data,d.target,test_size=.25,random_state=42,stratify=d.target)
m=make_pipeline(StandardScaler(),LogisticRegression(max_iter=1000)).fit(a,c);p=m.predict(b)
print("Accuracy:",accuracy_score(e,p));print(classification_report(e,p,target_names=d.target_names))
print("New instance:",d.target_names[m.predict([[5.1,3.5,1.4,.2]])[0]])
