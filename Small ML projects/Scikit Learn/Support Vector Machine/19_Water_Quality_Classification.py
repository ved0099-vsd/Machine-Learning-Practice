# SVM - Water Quality Classification

from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler

def main():

    # Features: pH Level, Turbidity (NTU)
    X = [
        [7.0, 1],
        [7.2, 2],
        [6.8, 3],
        [7.5, 2],
        [6.9, 4],
        [7.1, 3],
        [5.0, 15],
        [5.5, 18],
        [9.5, 20],
        [10.0, 25],
        [4.5, 22],
        [11.0, 30]
    ]

    # 0 = Suitable, 1 = Unsuitable
    y = [
        0, 0, 0, 0, 0, 0,
        1, 1, 1, 1, 1, 1
    ]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = SVC(kernel="rbf")
    model.fit(X_scaled, y)

    new_samples = [
        [7.1, 2],
        [5.2, 17],
        [9.8, 23]
    ]

    new_scaled = scaler.transform(new_samples)
    prediction = model.predict(new_scaled)

    print("Water Samples:", new_samples)
    print("Predictions:", prediction)

    for i in range(len(prediction)):
        if prediction[i] == 0:
            print("Sample", i + 1, ": Suitable")
        else:
            print("Sample", i + 1, ": Unsuitable")

if __name__ == "__main__":
    main()