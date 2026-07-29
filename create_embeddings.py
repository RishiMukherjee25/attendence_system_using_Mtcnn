import os
import pickle
import numpy as np
import cv2

from keras_facenet import FaceNet

embedder = FaceNet()

DATASET_PATH = "dataset"

embeddings = []
names = []

for person in os.listdir(DATASET_PATH):

    person_path = os.path.join(DATASET_PATH, person)

    if not os.path.isdir(person_path):
        continue

    for image_name in os.listdir(person_path):

        image_path = os.path.join(person_path, image_name)

        try:

            image = cv2.imread(image_path)

            if image is None:
                print("Cannot read:", image_path)
                continue

            image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

            # FaceNet input size
            image = cv2.resize(image, (160,160))

            embedding = embedder.embeddings([image])[0]

            embeddings.append(embedding)
            names.append(person)

            print("Processed:", person, image_name)

        except Exception as e:

            print("Error:", image_path)
            print(e)

data = {
    "embeddings": embeddings,
    "names": names
}

os.makedirs("embeddings", exist_ok=True)

with open("embeddings/face_embeddings.pkl","wb") as f:

    pickle.dump(data,f)

print("--------------------------------")
print("Total Images :",len(embeddings))
print("Embedding File Saved Successfully")