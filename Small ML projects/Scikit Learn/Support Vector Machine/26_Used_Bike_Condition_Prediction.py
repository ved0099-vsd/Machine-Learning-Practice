# SVM - Used Bike Condition Prediction

from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler

def main():

    # Features: Bike Age (Years), Kilometres Driven
    X = [
        [1, 5000],
        [2, 8000],
        [1, 7000],
        [3, 10000],
        [2, 9000],
        [3, 12000],
        [8, 65000],
        [9, 75000],
        [7, 60000],
        [10, 85000],
        [8, 70000],
        [9, 90000]
    ]

    # 0 = Good Condition, 1 = Poor Condition
    y = [
        0, 0, 0, 0, 0, 0,
        1, 1, 1, 1, 1, 1
    ]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = SVC(kernel="rbf")
    model.fit(X_scaled, y)

    new_bikes = [
        [2, 7500],
        [9, 80000],
        [4, 20000]
    ]

    new_scaled = scaler.transform(new_bikes)
    prediction = model.predict(new_scaled)

    print("Bike Details:", new_bikes)
    print("Predictions:", prediction)

    for i in range(len(prediction)):
        if prediction[i] == 0:
            print("Bike", i + 1, ": Good Condition")
        else:
            print("Bike", i + 1, ": Poor Condition")

if __name__ == "__main__":
    main()