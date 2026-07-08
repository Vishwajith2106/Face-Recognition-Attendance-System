import cv2
import os


def register_face(person_name):

    # Create dataset folder if it doesn't exist
    dataset_path = "dataset"
    person_path = os.path.join(dataset_path, person_name)

    os.makedirs(person_path, exist_ok=True)

    # Load Haar Cascade
    face_detector = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    if face_detector.empty():
        print("Error: Haar Cascade file not loaded!")
        return False

    print("Haar Cascade loaded successfully.")

    # Open Camera
    camera = cv2.VideoCapture(1)

    if not camera.isOpened():
        print("Error: Could not open camera.")
        return False

    count = 0

    print("Capturing images... Press 'q' to quit.")

    while True:

        ret, frame = camera.read()

        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        faces = face_detector.detectMultiScale(
            gray,
            scaleFactor=1.3,
            minNeighbors=5
        )

        for (x, y, w, h) in faces:

            count += 1

            face = gray[y:y+h, x:x+w]

            filename = os.path.join(
                person_path,
                f"img{count}.jpg"
            )

            cv2.imwrite(filename, face)

            cv2.rectangle(
                frame,
                (x, y),
                (x+w, y+h),
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                f"Image {count}/100",
                (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (255, 0, 0),
                2
            )

        cv2.imshow("Face Registration", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

        if count >= 100:
            break

    camera.release()
    cv2.destroyAllWindows()

    print(f"{count} images saved successfully.")

    return True


# --------------------------------------
# Run directly from terminal (optional)
# --------------------------------------

if __name__ == "__main__":

    name = input("Enter person's name: ")

    register_face(name)