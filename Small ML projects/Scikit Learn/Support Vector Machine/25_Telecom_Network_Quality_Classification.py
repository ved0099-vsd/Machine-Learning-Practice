# SVM - Telecom Network Quality Classification

from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler

def main():

    # Features: Signal Strength (dBm), Latency (ms)
    X = [
        [-50, 10],
        [-55, 15],
        [-60, 12],
        [-52, 18],
        [-58, 20],
        [-62, 14],
        [-90, 150],
        [-95, 180],
        [-85, 130],
        [-92, 200],
        [-88, 160],
        [-98, 220]
    ]

    # 0 = Good Quality, 1 = Poor Quality
    y = [
        0, 0, 0, 0, 0, 0,
        1, 1, 1, 1, 1, 1
    ]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = SVC(kernel="rbf")
    model.fit(X_scaled, y)

    new_connections = [
        [-53, 12],
        [-93, 190],
        [-60, 17]
    ]

    new_scaled = scaler.transform(new_connections)
    prediction = model.predict(new_scaled)

    print("Network Details:", new_connections)
    print("Predictions:", prediction)

    for i in range(len(prediction)):
        if prediction[i] == 0:
            print("Connection", i + 1, ": Good Quality")
        else:
            print("Connection", i + 1, ": Poor Quality")

if __name__ == "__main__":
    main()