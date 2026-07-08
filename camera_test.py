import cv2

# Try camera indexes from 0 to 4
for index in range(5):
    print(f"Trying camera index {index}...")

    cap = cv2.VideoCapture(index)

    if cap.isOpened():
        ret, frame = cap.read()

        if ret:
            print(f"Success! Camera found at index {index}")

            while True:
                ret, frame = cap.read()

                if not ret:
                    break

                cv2.imshow("Camera Test", frame)

                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break

            cap.release()
            cv2.destroyAllWindows()
            exit()

    cap.release()

print("No camera found.")