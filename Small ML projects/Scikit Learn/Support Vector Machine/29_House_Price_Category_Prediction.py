# SVM - House Price Classification

from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler

def main():

    # Features: Area (sq. ft.), Number of Bedrooms
    X = [
        [500, 1],
        [600, 1],
        [700, 2],
        [750, 2],
        [800, 2],
        [900, 3],
        [1800, 3],
        [2000, 3],
        [2200, 4],
        [2500, 4],
        [2800, 5],
        [3000, 5]
    ]

    # 0 = Low Price, 1 = High Price
    y = [
        0, 0, 0, 0, 0, 0,
        1, 1, 1, 1, 1, 1
    ]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = SVC(kernel="rbf")
    model.fit(X_scaled, y)

    new_houses = [
        [650, 2],
        [2400, 4],
        [850, 3]
    ]

    new_scaled = scaler.transform(new_houses)
    prediction = model.predict(new_scaled)

    print("House Details:", new_houses)
    print("Predictions:", prediction)

    for i in range(len(prediction)):
        if prediction[i] == 0:
            print("House", i + 1, ": Low Price")
        else:
            print("House", i + 1, ": High Price")

if __name__ == "__main__":
    main()