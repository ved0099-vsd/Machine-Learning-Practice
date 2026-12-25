# SVM - Vehicle Fuel Efficiency Classification

from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler

def main():

    # Features: Engine Capacity (CC), Vehicle Weight (kg)
    X = [
        [800, 750],
        [1000, 850],
        [900, 800],
        [1100, 900],
        [1200, 950],
        [1000, 880],
        [2000, 1400],
        [2200, 1500],
        [2500, 1600],
        [2800, 1700],
        [3000, 1800],
        [2400, 1550]
    ]

    # 0 = High Efficiency, 1 = Low Efficiency
    y = [
        0, 0, 0, 0, 0, 0,
        1, 1, 1, 1, 1, 1
    ]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = SVC(kernel="rbf")
    model.fit(X_scaled, y)

    new_vehicles = [
        [950, 820],
        [2600, 1650],
        [1200, 900]
    ]

    new_scaled = scaler.transform(new_vehicles)
    prediction = model.predict(new_scaled)

    print("Vehicle Details:", new_vehicles)
    print("Predictions:", prediction)

    for i in range(len(prediction)):
        if prediction[i] == 0:
            print("Vehicle", i + 1, ": High Fuel Efficiency")
        else:
            print("Vehicle", i + 1, ": Low Fuel Efficiency")

if __name__ == "__main__":
    main()