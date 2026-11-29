import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
import joblib

#Load dataset
df = pd.read_csv("D:\Project_fastapi\heart_disease_predictor\data\heart.csv")

#Display first 5 rows
print(df.head())

#display info

print(df.info())

#check targets
print(df["target"].value_counts())

#Separate features and target

X =df.drop("target",axis=1)
Y=df["target"]

print(X.head())
print(Y.head())

print("Features shape:", X.shape)
print("Target shape:", Y.shape)

#Train_test_split
X_train,X_test,Y_train,Y_test = train_test_split(X,Y,test_size=0.2,random_state=42)

#Create model
model = LogisticRegression(max_iter=1000)

#Train_model
model.fit(X_train,Y_train)

print("Model trained successfully!")

#Save the model
joblib.dump(model, r"D:\Project_fastapi\heart_disease_predictor\model\heart_model.joblib")

print("Model saved successfully!")