import cv2
import os
from mtcnn import MTCNN


detector = MTCNN()


name = input("Enter person name: ")

save_path = f"dataset/{name}"

os.makedirs(save_path, exist_ok=True)


cap = cv2.VideoCapture(0)

count = 0

print("Press S to save face")
print("Press Q to quit")


while True:

    ret, frame = cap.read()

    if not ret:
        break


    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    faces = detector.detect_faces(rgb)


    for face in faces:

        x, y, w, h = face["box"]

        x = max(0, x)
        y = max(0, y)


        # Face crop
        face_img = frame[y:y+h, x:x+w]


        # Rectangle
        cv2.rectangle(
            frame,
            (x,y),
            (x+w,y+h),
            (0,255,0),
            2
        )


        cv2.putText(
            frame,
            f"Images: {count}",
            (10,20),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0,255,0),
            2
        )


        key = cv2.waitKey(1)


        if key == ord('s'):

            file_path = f"{save_path}/{count}.jpg"

            cv2.imwrite(file_path, face_img)

            print("Saved:", file_path)

            count += 1



    cv2.imshow("Capture Faces", frame)


    if cv2.waitKey(1) & 0xFF == ord('q'):
        break



cap.release()
cv2.destroyAllWindows()