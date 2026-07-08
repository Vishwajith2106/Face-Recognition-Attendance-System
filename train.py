import cv2
import os
import numpy as np

# Create LBPH Face Recognizer
recognizer = cv2.face.LBPHFaceRecognizer_create()

# Path to dataset folder
dataset_path = "dataset"

faces = []
labels = []

# Dictionary to store ID -> Name mapping
label_map = {}

current_label = 0

# Read each person's folder
for person_name in os.listdir(dataset_path):

    person_folder = os.path.join(dataset_path, person_name)

    # Skip if not a folder
    if not os.path.isdir(person_folder):
        continue

    # Assign an ID to the person
    label_map[current_label] = person_name

    print(f"Reading images of {person_name}...")

    # Read every image inside the person's folder
    for image_name in os.listdir(person_folder):

        image_path = os.path.join(person_folder, image_name)

        # Read image in grayscale
        image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

        if image is None:
            continue

        faces.append(image)
        labels.append(current_label)

    current_label += 1

# Convert labels into NumPy array
labels = np.array(labels)

print("\nTraining the model... Please wait...")

# Train the recognizer
recognizer.train(faces, labels)

# Create trainer folder if it doesn't exist
os.makedirs("trainer", exist_ok=True)

# Save the trained model
recognizer.save("trainer/trainer.yml")

print("\n====================================")
print("Model trained successfully!")
print("Model saved at: trainer/trainer.yml")
print("====================================")

# Display label mapping
print("\nPerson ID Mapping:")
for id, name in label_map.items():
    print(f"{id} --> {name}")