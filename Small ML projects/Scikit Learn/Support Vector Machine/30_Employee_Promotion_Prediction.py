# SVM - Employee Promotion Prediction

from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler

def main():

    # Features: Experience (Years), Performance Score
    X = [
        [1, 40],
        [2, 45],
        [3, 50],
        [2, 48],
        [4, 55],
        [3, 52],
        [7, 85],
        [8, 90],
        [9, 95],
        [6, 80],
        [10, 92],
        [8, 88]
    ]

    # 0 = Not Promoted, 1 = Promoted
    y = [
        0, 0, 0, 0, 0, 0,
        1, 1, 1, 1, 1, 1
    ]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = SVC(kernel="rbf")
    model.fit(X_scaled, y)

    new_employees = [
        [2, 46],
        [8, 90],
        [5, 65]
    ]

    new_scaled = scaler.transform(new_employees)
    prediction = model.predict(new_scaled)

    print("Employee Details:", new_employees)
    print("Predictions:", prediction)

    for i in range(len(prediction)):
        if prediction[i] == 0:
            print("Employee", i + 1, ": Not Promoted")
        else:
            print("Employee", i + 1, ": Promoted")

if __name__ == "__main__":
    main()