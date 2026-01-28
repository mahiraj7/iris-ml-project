from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
import pickle
X, y = load_iris(return_X_y=True)
model = RandomForestClassifier()
model.fit(X, y)
pickle.dump(model, open("C:/iris-ml-project/model/model.pkl", "wb"))
print("Model trained & saved")
