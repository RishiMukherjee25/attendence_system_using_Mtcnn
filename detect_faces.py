import cv2
from mtcnn import MTCNN

# MTCNN detector load
detector = MTCNN()

# Webcam start
cap = cv2.VideoCapture(0)

while True:

    ret, frame = cap.read()

    if not ret:
        print("Camera not found")
        break

    # OpenCV BGR hota hai, MTCNN ko RGB chahiye
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Face detect
    faces = detector.detect_faces(rgb_frame)

    # Har detected face ke liye
    for face in faces:

        x, y, width, height = face["box"]

        # Negative values handle karna
        x = max(0, x)
        y = max(0, y)

        # Rectangle draw
        cv2.rectangle(
            frame,
            (x, y),
            (x + width, y + height),
            (0, 255, 0),
            2
        )

        # Confidence show
        confidence = face["confidence"]

        cv2.putText(
            frame,
            f"{confidence:.2f}",
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0,255,0),
            2
        )

    # Window show
    cv2.imshow("MTCNN Face Detection", frame)

    # Q dabane par close
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


cap.release()
cv2.destroyAllWindows()