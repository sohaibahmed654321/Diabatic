import pandas as p
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split


data = p.read_csv("diabetes2.csv")

data = data.replace({"Yes":1, "No": 0, "yes": 1, "no": 0})
x = data[["Glucose","Insulin", "BMI", "DiabetesPedigreeFunction", "BloodPressure"]]
y = data["Outcome"]
data = data.dropna()

xtrain, xtest, ytrain, ytest = train_test_split(x,y, test_size = 0.3, random_state = 50)

model = LogisticRegression(max_iter=100)
model.fit(xtrain, ytrain)

Glucose = float(input("Enter Glucose : "))
Insulin = float(input("Enter Insulin : "))
BMI = float(input("Enter BMI : "))
DiabetesPedigreeFunction = float(input("Enter Diabetes : "))
BloodPressure = float(input("Enter BP : "))



user_input = [[Glucose,Insulin, BMI, DiabetesPedigreeFunction, BloodPressure]]
Prediction = model.predict_proba(user_input)
predict = Prediction[0][0] * 100


if(predict >= 50):
    print(f"Aap ko Diabetes ho sakta he, itne chances he {predict:.2f}%")
else:

     print(f"Aap ko Diabetes nhi hosakta he jao jee lo apni zindagi")