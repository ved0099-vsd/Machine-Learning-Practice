# SVM - Product Quality Detection

from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler

def main():

    # Features: Product Weight (grams), Production Temperature (°C)
    X = [
        [100, 180],
        [105, 182],
        [98, 178],
        [102, 185],
        [103, 180],
        [99, 183],
        [130, 220],
        [135, 225],
        [125, 215],
        [140, 230],
        [128, 218],
        [138, 228]
    ]

    # 0 = Non-Defective, 1 = Defective
    y = [
        0, 0, 0, 0, 0, 0,
        1, 1, 1, 1, 1, 1
    ]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = SVC(kernel="rbf")
    model.fit(X_scaled, y)

    new_products = [
        [101, 181],
        [132, 222],
        [100, 184]
    ]

    new_scaled = scaler.transform(new_products)
    prediction = model.predict(new_scaled)

    print("Product Details:", new_products)
    print("Predictions:", prediction)

    for i in range(len(prediction)):
        if prediction[i] == 0:
            print("Product", i + 1, ": Non-Defective")
        else:
            print("Product", i + 1, ": Defective")

if __name__ == "__main__":
    main()