from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import AgglomerativeClustering
from sklearn.metrics import silhouette_score
X,_=load_iris(return_X_y=True);X=StandardScaler().fit_transform(X)
m=AgglomerativeClustering(n_clusters=3,linkage="ward").fit(X)
print("Labels:",m.labels_[:20],"Silhouette:",silhouette_score(X,m.labels_))
