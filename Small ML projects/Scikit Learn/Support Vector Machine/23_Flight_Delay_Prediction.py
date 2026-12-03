# SVM - Flight Delay Classification

from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler

def main():

    # Features: Flight Distance (km), Departure Hour
    X = [
        [200, 8],
        [300, 9],
        [400, 10],
        [250, 11],
        [350, 8],
        [450, 9],
        [800, 18],
        [900, 19],
        [1000, 20],
        [850, 21],
        [950, 18],
        [1100, 19]
    ]

    # 0 = On Time, 1 = Delayed
    y = [
        0, 0, 0, 0, 0, 0,
        1, 1, 1, 1, 1, 1
    ]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = SVC(kernel="rbf")
    model.fit(X_scaled, y)

    new_flights = [
        [300, 9],
        [950, 20],
        [400, 10]
    ]

    new_scaled = scaler.transform(new_flights)
    prediction = model.predict(new_scaled)

    print("Flight Details:", new_flights)
    print("Predictions:", prediction)

    for i in range(len(prediction)):
        if prediction[i] == 0:
            print("Flight", i + 1, ": On Time")
        else:
            print("Flight", i + 1, ": Delayed")

if __name__ == "__main__":
    main()