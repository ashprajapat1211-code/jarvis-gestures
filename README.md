# J.A.R.V.I.S. OS - Anti-Gravity Gesture Control System

An advanced, system-wide gesture control interface for laptops. Using hands-free spatial gestures, users can interact with their operating system as if files and windows are floating weightlessly. The system supports a local webcam pipeline, custom gesture training, and a zero-install mobile web remote controller to use any Android/iOS device as an air mouse over WebSockets.

---

## 🌌 System Architecture

```
                 +---------------------------------------------+
                 |            Local Webcam Stream              |
                 +----------------------+----------------------+
                                        | (OpenCV Frame Capture)
                                        v
                 +----------------------+----------------------+
                 |          MediaPipe Joint Tracking           |
                 +----------------------+----------------------+
                                        | (21 3D Landmarks)
                                        v
                 +----------------------+----------------------+
                 |      Scale-Invariant Feature Extraction      |
                 +----------------------+----------------------+
                                        | (210 Pairwise Distances)
                                        v
                 +----------------------+----------------------+
                 |      KNN / Geometric Gesture Classifier      |
                 +----------------------+----------------------+
                                        | (Pinch, Fist, Scroll, Custom)
                                        v
                 +----------------------+----------------------+
                 |       Action Mapping & EMA Smoothing         |
                 +----------------------+----------------------+
                                        | (PyAutoGUI Coordinate Injection)
                                        v
                 +----------------------+----------------------+
                 |             System OS Execution             |
                 +---------------------------------------------+
```

### Remote Android Controller Architecture
If a user prefers remote webcam tracking (e.g., using an Android phone as a desk camera):
1. The user scans the **QR code** on the desktop HUD.
2. The phone browser opens `http://<laptop-ip>:8000/remote`.
3. The mobile browser captures camera frames, runs **MediaPipe Tasks-Vision JS** locally, and streams hand landmarks over **WebSockets** back to the laptop on `/ws/gestures`.
4. The laptop backend translates the remote coordinates and executes inputs system-wide.

---

## ⚡ Core Features

1. **Full-Screen OS Cursor Control**:
   - **Hover/Pointer**: Point index finger to glide the mouse pointer smoothly across the desktop.
   - **Pinch / Left-Click**: Pinch thumb and index tips together to left-click. Hold the pinch to drag files/windows.
   - **Fist / Grab**: Form a fist to perform mouse down (grab) and release to drop.
   - **Scroll**: Extend index and middle fingers together, then move the hand vertically to scroll through viewports.
2. **Real-Time Camera HUD**: A multithreaded camera feed overlaid with custom-drawn joints (cyan joints, orange connection lines, and active tracking zone).
3. **Dynamic Custom Pose Recorder**: Enters Training Mode via the HUD, counts down 3 seconds, samples 30 frames, and averages the pairwise distance vector to save custom poses instantly to `gestures.json`.
4. **EMA Cursor Smoothing**: Eliminates hand tremors using an Exponential Moving Average (EMA) filter, giving the pointer a fluid, inertia-like weightless slide.

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8 to 3.13 (Verified on Python 3.13)
- Laptop webcam

### Installation
1. Clone this repository and navigate to the project directory:
   ```bash
   cd "d:/new stufff"
   ```
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application
To launch the J.A.R.V.I.S. Desktop HUD with spatial gestures:
```bash
python run.py
```
- Select the **[ GESTURES ]** tab on the top menu.
- Click **⚡ START GESTURE ENGINE** to boot the camera tracking.
- Turn on your hand tracking and navigate the screen.

---

## 📱 Mobile Remote Connection (Android & iOS)

To use your mobile phone's camera for tracking:
1. Ensure both your computer and phone are connected to the **same Wi-Fi network**.
2. Run `python run.py` or the compiled binary to start the server.
3. Open the **[ GESTURES ]** tab.
4. Scan the generated QR code or navigate to `http://<laptop-ip>:8000/remote` in your phone's browser (Chrome or Safari).
5. Grant camera permissions and tap **⚡ START TRACKER**.

---

## 📦 Compilation & Packaging

### Compiling Windows Standalone Executable (`.exe`)
We package the Python script into a single standalone binary using PyInstaller.

Run the following command:
```bash
python -m PyInstaller --onefile --noconsole --name="JARVIS_AntiGravity" --add-data "frontend;frontend" --add-data "app/hand_landmarker.task;app" --collect-all mediapipe --collect-all uvicorn --collect-all fastapi --collect-all websockets run.py
```
This will compile and generate `JARVIS_AntiGravity.exe` in the `dist/` directory.

- **Note on macOS**: The codebase is fully compatible with macOS. To package on macOS, run the same PyInstaller command using a colon `:` instead of a semicolon `;` for the `--add-data` separators.
