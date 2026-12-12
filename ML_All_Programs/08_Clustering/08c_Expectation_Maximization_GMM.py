from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.mixture import GaussianMixture
from sklearn.metrics import silhouette_score
X,_=load_iris(return_X_y=True);X=StandardScaler().fit_transform(X)
m=GaussianMixture(n_components=3,random_state=42).fit(X);labels=m.predict(X)
print("Labels:",labels[:20],"EM converged:",m.converged_,"Silhouette:",silhouette_score(X,labels))
