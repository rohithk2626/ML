from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
X,_=load_iris(return_X_y=True);X=StandardScaler().fit_transform(X)
m=KMeans(n_clusters=3,random_state=42,n_init=10).fit(X)
print("Labels:",m.labels_[:20],"Centroids:",m.cluster_centers_,"Silhouette:",silhouette_score(X,m.labels_))
