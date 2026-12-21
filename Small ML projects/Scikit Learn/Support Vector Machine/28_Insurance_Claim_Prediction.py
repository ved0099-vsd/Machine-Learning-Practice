# SVM - Insurance Claim Prediction

from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler

def main():

    # Features: Vehicle Age (Years), Claim Amount (₹ Thousands)
    X = [
        [1, 20],
        [2, 25],
        [3, 30],
        [2, 22],
        [4, 35],
        [3, 28],
        [8, 200],
        [9, 250],
        [7, 180],
        [10, 300],
        [8, 220],
        [9, 280]
    ]

    # 0 = Rejected, 1 = Approved
    y = [
        1, 1, 1, 1, 1, 1,
        0, 0, 0, 0, 0, 0
    ]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = SVC(kernel="rbf")
    model.fit(X_scaled, y)

    new_claims = [
        [2, 24],
        [9, 260],
        [3, 32]
    ]

    new_scaled = scaler.transform(new_claims)
    prediction = model.predict(new_scaled)

    print("Claim Details:", new_claims)
    print("Predictions:", prediction)

    for i in range(len(prediction)):
        if prediction[i] == 1:
            print("Claim", i + 1, ": Approved")
        else:
            print("Claim", i + 1, ": Rejected")

if __name__ == "__main__":
    main()