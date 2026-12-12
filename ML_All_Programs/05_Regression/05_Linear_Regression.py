import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error,r2_score
X=np.array([1,2,3,4,5]).reshape(-1,1);y=np.array([2,4,5,4,5])
m=LinearRegression().fit(X,y);p=m.predict(X)
print("Slope",m.coef_[0],"Intercept",m.intercept_,"MSE",mean_squared_error(y,p),"R2",r2_score(y,p))
print("Estimate at X=6:",m.predict([[6]])[0])
