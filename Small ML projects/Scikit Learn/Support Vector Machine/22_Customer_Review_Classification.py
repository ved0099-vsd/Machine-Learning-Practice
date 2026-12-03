# SVM - Customer Review Classification

from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler

def main():

    # Features: Rating (1-5), Review Length (words)
    X = [
        [5, 40],
        [5, 50],
        [4, 35],
        [5, 60],
        [4, 45],
        [5, 55],
        [1, 10],
        [2, 15],
        [1, 20],
        [2, 12],
        [1, 18],
        [2, 22]
    ]

    # 0 = Positive, 1 = Negative
    y = [
        0, 0, 0, 0, 0, 0,
        1, 1, 1, 1, 1, 1
    ]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = SVC(kernel="rbf")
    model.fit(X_scaled, y)

    new_reviews = [
        [5, 45],
        [1, 15],
        [4, 50]
    ]

    new_scaled = scaler.transform(new_reviews)
    prediction = model.predict(new_scaled)

    print("Review Details:", new_reviews)
    print("Predictions:", prediction)

    for i in range(len(prediction)):
        if prediction[i] == 0:
            print("Review", i + 1, ": Positive")
        else:
            print("Review", i + 1, ": Negative")

if __name__ == "__main__":
    main()