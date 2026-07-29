import cv2
import pickle
import numpy as np
import time

from mtcnn import MTCNN
from keras_facenet import FaceNet

from attendance import check_in, check_out


# -----------------------------
# Time Settings
# -----------------------------

# Testing ke liye 30 sec
# Final ke liye 300 sec (5 min)
REQUIRED_TIME = 10


# -----------------------------
# Tracking Variables
# -----------------------------

face_start_time = {}
attendance_marked = {}

last_detected_time = {}

checked_out = {}


# -----------------------------
# Load Model
# -----------------------------

with open(
    "models/face_recognition_model.pkl",
    "rb"
) as f:

    model = pickle.load(f)


# FaceNet

embedder = FaceNet()


# MTCNN

detector = MTCNN()


# Webcam

cap = cv2.VideoCapture(0)



while True:


    ret, frame = cap.read()

    if not ret:
        break



    rgb = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2RGB
    )


    faces = detector.detect_faces(rgb)


    current_faces = []



    for face in faces:


        x, y, w, h = face["box"]


        x = max(0,x)
        y = max(0,y)



        face_crop = rgb[
            y:y+h,
            x:x+w
        ]


        if face_crop.size == 0:
            continue



        if face_crop.shape[0] < 50:
            continue



        face_crop = cv2.resize(
            face_crop,
            (160,160)
        )



        embedding = embedder.embeddings(
            [face_crop]
        )



        prediction = model.predict(
            embedding
        )[0]


        probability = np.max(
            model.predict_proba(embedding)
        )



        name = "Unknown"

        color = (0,0,255)



        if probability > 0.75:


            name = prediction

            color = (0,255,0)


            current_faces.append(name)



            current_time = time.time()



            # Last seen update

            last_detected_time[name] = current_time



            # Start timer

            if name not in face_start_time:

                face_start_time[name] = current_time



            duration = (
                current_time -
                face_start_time[name]
            )



            # Check-in after 5 min

            if duration >= REQUIRED_TIME:


                if name not in attendance_marked:


                    check_in(name)


                    attendance_marked[name] = True


                    print(
                        name,
                        "Checked In"
                    )



        cv2.rectangle(
            frame,
            (x,y),
            (x+w,y+h),
            color,
            2
        )



        cv2.putText(
            frame,
            f"{name} {probability:.2f}",
            (x,y-10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            color,
            2
        )



    # -----------------------------
    # Auto Checkout Logic
    # -----------------------------


    for person in list(attendance_marked.keys()):


        if person not in current_faces:


            if person in last_detected_time:


                absent_time = (
                    time.time()
                    -
                    last_detected_time[person]
                )


                if absent_time >= REQUIRED_TIME:


                    if person not in checked_out:


                        check_out(person)


                        checked_out[person] = True


                        print(
                            person,
                            "Checked Out"
                        )



    cv2.imshow(
        "Attendance System",
        frame
    )



    if cv2.waitKey(1) & 0xFF == ord("q"):

        break



cap.release()

cv2.destroyAllWindows()