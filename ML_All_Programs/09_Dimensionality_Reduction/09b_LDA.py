from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
X,y=load_iris(return_X_y=True);X=StandardScaler().fit_transform(X);m=LinearDiscriminantAnalysis(n_components=2);Z=m.fit_transform(X,y)
print("Shapes:",X.shape,Z.shape,"Explained variance:",m.explained_variance_ratio_);print(Z[:5])
