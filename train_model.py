import pickle
from sklearn.svm import SVC

# Load embeddings
with open("embeddings/face_embeddings.pkl", "rb") as f:
    data = pickle.load(f)

X = data["embeddings"]
y = data["names"]

print("Training on", len(X), "images")

# Train SVM
model = SVC(
    kernel="linear",
    probability=True
)

model.fit(X, y)

# Save model
with open("models/face_recognition_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model Saved Successfully")