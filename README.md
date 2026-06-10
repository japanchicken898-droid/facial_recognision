# facial_recognision
Here is a clean, comprehensive README.md tailored specifically for your project based on the structure and files visible in Screenshot 2026-06-10 at 17.17.54.jpg.

It includes the path-handling fix mentioned earlier, setup instructions, and a clear guide on how to add reference images.

Facial Recognition Attendance / Verification System
A Python-based, real-time facial recognition application that captures video from a webcam, detects faces using the retinaface backend, and matches them against a local database of known individuals using the FaceNet model via the DeepFace framework.

Project Structure
As seen in your workspace layout:

Plaintext
FACIAL-RECOGNISION/
├── facereg_env/          # Python Virtual Environment
├── known_faces/          # Folder containing reference images of authorized users
│   └── deepak.jpg        # Example reference image for face matching
└── app.py                # Main application script handling webcam feed and DeepFace matching
Prerequisites
Before running the application, ensure you have the following installed:

Python 3.8 or higher

A working webcam

Required Dependencies
deepface (for face detection and recognition)

opencv-python (for handling the webcam video stream and drawing overlays)

retinaface (automatically managed by DeepFace as the specified detector backend)

pandas (used internally by DeepFace to parse database matches)

Setup & Installation
Clone or Open the Project Directory:
Navigate to your project root folder where app.py is located.

Activate your Virtual Environment:
Depending on your operating system, run one of the following commands in your terminal:

macOS/Linux:

source facereg_env/bin/activate

   * **Windows (Command Prompt):**
     ```cmd
facereg_env\Scripts\activate
Install Dependencies:
Ensure you have the required packages installed inside your virtual environment:

Bash
pip install deepface opencv-python tf-keras pandas
   *(Note: DeepFace relies on a TensorFlow backend; `tf-keras` ensures compatibility with recent versions).*

---

## How It Works

1. **Database Setup:** The script scans the `known_faces/` directory. It uses the file names (excluding extensions) as the identities (e.g., `deepak.jpg` becomes the identity label `"deepak"`).
2. **Webcam Stream:** OpenCV initializes your default webcam (`VideoCapture(0)`) and processes frames in a continuous loop.
3. **Face Detection & Alignment:** `DeepFace.find()` utilizes the `retinaface` backend to pinpoint the exact bounding box of any face in the frame.
4. **Feature Matching:** The detected face is converted into a vector embedding and compared against the pre-computed embeddings of images in the `known_faces/` folder using the `FaceNet` model.
5. **UI Overlay:** If a match is found, a green bounding box is drawn around the face, and their name is overlaid above it in real time.

---

## Configuration & Usage

### Adding Known Faces
To register a person in the system:
1. Locate the `known_faces/` folder.
2. Drop a clear, forward-facing image of the person into the folder.
3. Name the file exactly how you want their label to appear on screen (e.g., `deepak.jpg` or `john_doe.png`).

### Running the Application
Execute the main script from your terminal:
```bash
python app.py
To Quit: Press the q key on your keyboard while focusing on the video playback window to safely release the camera stream and close the application.

Troubleshooting
"Passed path known_faces does not exist!" Error
If DeepFace throws an error indicating the database path does not exist, it means the terminal is executing from a different working directory. The script uses dynamic absolute path resolution to fix this:

Python
# Dynamically resolves the absolute path relative to app.py
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(SCRIPT_DIR, "known_faces")
This ensures that no matter where your terminal is pointing, the script will always find your known_faces folder seamlessly.
