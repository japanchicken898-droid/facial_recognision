import cv2python3 app.py
from deepface import DeepFace
import os

# Set up database path
db_path = "known_faces"

if not os.path.exists(db_path):
    os.makedirs(db_path)
    print(f"[INFO] Created '{db_path}' folder. Please drop reference images inside it!")

print("[INFO] Starting video stream... Press 'q' to quit.")
video_capture = cv2.VideoCapture(0)

while True:
    ret, frame = video_capture.read()
    if not ret:
        print("[ERROR] Could not read frame from webcam.")
        break

    try:
        # DeepFace scans the frame and matches it against your 'known_faces' folder
        dfs = DeepFace.find(img_path=frame, db_path=db_path, model_name="FaceNet", enforce_detection=False, detector_backend="retinaface")        
        if len(dfs) > 0 and not dfs[0].empty:
            # Extract coordinates of the detected face bounding box
            source_x = int(dfs[0]['source_x'].iloc[0])
            source_y = int(dfs[0]['source_y'].iloc[0])
            source_w = int(dfs[0]['source_w'].iloc[0])
            source_h = int(dfs[0]['source_h'].iloc[0])
            
            # Extract the filename and parse the matched person's name
            identity_path = dfs[0]['identity'].iloc[0]
            filename = os.path.basename(identity_path)
            name = os.path.splitext(filename)[0]
            
            # Draw standard Green bounding box and text label overlay
            cv2.rectangle(frame, (source_x, source_y), (source_x + source_w, source_y + source_h), (0, 255, 0), 2)
            cv2.putText(frame, name, (source_x, source_y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
    except Exception as e:
        # Keeps the frame looping smoothly if a face isn't clear or matches fail
        print(f"[DEBUG] Error occurred: {e}")

    # Show the interactive frame window
    cv2.imshow('Facial Recognition System (DeepFace)', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video_capture.release()
cv2.destroyAllWindows()
print("[INFO] Stream closed down successfully.")