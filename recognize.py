import cv2
import os
from attendance import mark_attendance

# -----------------------------
# Load Face Recognizer
# -----------------------------
recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("trainer/trainer.yml")

# -----------------------------
# Load Haar Cascade
# -----------------------------
face_detector = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

if face_detector.empty():
    print("Error loading Haar Cascade!")
    exit()

# -----------------------------
# Load Registered Person Names
# -----------------------------
dataset_path = "dataset"

names = {}

for idx, person in enumerate(sorted(os.listdir(dataset_path))):
    person_path = os.path.join(dataset_path, person)

    if os.path.isdir(person_path):
        names[idx] = person

print("Registered Persons:")
for key, value in names.items():
    print(f"{key} --> {value}")

# -----------------------------
# Open Camera
# -----------------------------
camera = cv2.VideoCapture(1)   # Use 1 for DroidCam

if not camera.isOpened():
    print("Could not open camera.")
    exit()

print("\nFace Recognition Started...")
print("Press 'q' to Exit.\n")

# Keep track of attendance already marked during this run
marked_today = set()

while True:

    ret, frame = camera.read()

    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_detector.detectMultiScale(
        gray,
        scaleFactor=1.2,
        minNeighbors=5,
        minSize=(80, 80)
    )

    for (x, y, w, h) in faces:

        face = gray[y:y+h, x:x+w]

        id, confidence = recognizer.predict(face)

        if confidence < 70:

            name = names.get(id, "Unknown")

            # Mark attendance only once while the program is running
            if name not in marked_today:
                mark_attendance(name)
                marked_today.add(name)

            color = (0, 255, 0)
            text = name

        else:

            color = (0, 0, 255)
            text = "Unknown"

        cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)

        cv2.putText(
            frame,
            text,
            (x, y-10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            color,
            2
        )

        cv2.putText(
            frame,
            f"Confidence: {100-confidence:.2f}%",
            (x, y+h+25),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            color,
            2
        )

    cv2.imshow("Face Recognition Attendance System", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()