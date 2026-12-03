# SVM - Student Placement Prediction

from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler

def main():

    # Features: Aptitude Score, Coding Score
    X = [
        [85, 90],
        [80, 85],
        [90, 95],
        [75, 80],
        [88, 92],
        [78, 82],
        [30, 25],
        [40, 35],
        [35, 30],
        [45, 40],
        [25, 20],
        [38, 32]
    ]

    # 0 = Not Placed, 1 = Placed
    y = [
        1, 1, 1, 1, 1, 1,
        0, 0, 0, 0, 0, 0
    ]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = SVC(kernel="rbf")
    model.fit(X_scaled, y)

    new_students = [
        [82, 88],
        [35, 28],
        [70, 75]
    ]

    new_scaled = scaler.transform(new_students)
    prediction = model.predict(new_scaled)

    print("Student Scores:", new_students)
    print("Predictions:", prediction)

    for i in range(len(prediction)):
        if prediction[i] == 1:
            print("Student", i + 1, ": Likely to be Placed")
        else:
            print("Student", i + 1, ": Not Likely to be Placed")

if __name__ == "__main__":
    main()