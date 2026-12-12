from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import confusion_matrix,accuracy_score,precision_score,recall_score,f1_score
X,y=load_breast_cancer(return_X_y=True)
a,b,c,d=train_test_split(X,y,test_size=.25,random_state=42,stratify=y)
m=make_pipeline(StandardScaler(),KNeighborsClassifier(n_neighbors=5)).fit(a,c);p=m.predict(b)
tn,fp,fn,tp=confusion_matrix(d,p,labels=[0,1]).ravel()
print("TP FP TN FN:",tp,fp,tn,fn)
print("TPR:",recall_score(d,p),"FPR:",fp/(fp+tn))
print("Precision:",precision_score(d,p),"F-score:",f1_score(d,p),"Accuracy:",accuracy_score(d,p))
print("New instance prediction:",m.predict(b[:1])[0])
