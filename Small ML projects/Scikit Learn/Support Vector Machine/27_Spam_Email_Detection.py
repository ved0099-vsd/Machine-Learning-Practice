# SVM - Email Spam Detection

from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler

def main():

    # Features: Number of Links, Suspicious Keywords
    X = [
        [0, 0],
        [1, 0],
        [0, 1],
        [1, 1],
        [2, 0],
        [1, 2],
        [8, 7],
        [10, 8],
        [7, 9],
        [9, 10],
        [8, 6],
        [12, 11]
    ]

    # 0 = Not Spam, 1 = Spam
    y = [
        0, 0, 0, 0, 0, 0,
        1, 1, 1, 1, 1, 1
    ]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = SVC(kernel="rbf")
    model.fit(X_scaled, y)

    new_emails = [
        [1, 0],
        [9, 8],
        [2, 1]
    ]

    new_scaled = scaler.transform(new_emails)
    prediction = model.predict(new_scaled)

    print("Email Details:", new_emails)
    print("Predictions:", prediction)

    for i in range(len(prediction)):
        if prediction[i] == 0:
            print("Email", i + 1, ": Not Spam")
        else:
            print("Email", i + 1, ": Spam")

if __name__ == "__main__":
    main()