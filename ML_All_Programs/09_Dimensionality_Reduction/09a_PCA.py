from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
X,_=load_iris(return_X_y=True);X=StandardScaler().fit_transform(X);m=PCA(n_components=2);Z=m.fit_transform(X)
print("Shapes:",X.shape,Z.shape,"Explained variance:",m.explained_variance_ratio_);print(Z[:5])
