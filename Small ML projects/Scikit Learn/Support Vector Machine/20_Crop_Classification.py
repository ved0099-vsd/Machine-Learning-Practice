# SVM - Crop Classification

from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler

def main():

    # Features: Soil Moisture (%), Temperature (°C)
    X = [
        [60, 25],
        [65, 27],
        [70, 24],
        [68, 26],
        [72, 28],
        [75, 25],
        [20, 40],
        [25, 42],
        [30, 38],
        [18, 45],
        [28, 43],
        [22, 41]
    ]

    # 0 = Healthy, 1 = Unhealthy
    y = [
        0, 0, 0, 0, 0, 0,
        1, 1, 1, 1, 1, 1
    ]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = SVC(kernel="rbf")
    model.fit(X_scaled, y)

    new_samples = [
        [67, 26],
        [23, 42],
        [72, 27]
    ]

    new_scaled = scaler.transform(new_samples)
    prediction = model.predict(new_scaled)

    print("Crop Conditions:", new_samples)
    print("Predictions:", prediction)

    for i in range(len(prediction)):
        if prediction[i] == 0:
            print("Sample", i + 1, ": Healthy")
        else:
            print("Sample", i + 1, ": Unhealthy")

if __name__ == "__main__":
    main()