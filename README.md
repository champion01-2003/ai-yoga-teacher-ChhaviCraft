# 🧘‍♂️ AI Yoga Teacher (ChhaviCraft)

![Python](https://img.shields.io/badge/Python-3.9-blue)
![Framework](https://img.shields.io/badge/Flask-2.0-green)
![Computer Vision](https://img.shields.io/badge/MediaPipe-BlazePose-orange)
![Status](https://img.shields.io/badge/Status-Completed-success)

**A real-time Computer Vision application that acts as a personal yoga instructor.** This system uses advanced machine learning (MediaPipe) to detect human pose topology and calculates geometric angles between joints to provide instant, corrective feedback to the user.

---

## 🚀 Features

### 1. Real-Time Pose Correction
- **Live Camera Feed:** Captures video stream at 30 FPS using OpenCV.
- **Instant Feedback:** Visualizes the skeleton in **Green** (Correct Form) or **Red** (Incorrect Form).
- **Text Instructions:** Displays dynamic guidance (e.g., "Bend your knee more", "Straighten back").

### 2. Multi-Pose Support
The system currently supports 5 distinct yoga asanas across different categories:
- **Warrior I** (Strength)
- **Tree Pose** (Balance)
- **Cobra Pose** (Backbend)
- **Seated Forward Bend** (Flexibility)
- **Savasana** (Restorative)

### 3. Static Image Analysis
- Users can upload a photo from their gallery.
- The system generates a skeletal overlay and calculates joint angles for detailed static analysis.

### 4. Futuristic Dashboard (UI/UX)
- **Tech Stack:** HTML5, Tailwind CSS, JavaScript.
- **Theme:** Cyberpunk/Glassmorphism with neon accents.
- **Interactive:** Reference images update dynamically based on the selected pose.
- **Session Timer:** Tracks practice duration automatically.

---

## 🛠️ Technology Stack

| Component | Technology | Description |
| :--- | :--- | :--- |
| **Backend** | Python & Flask | Handles routing and video streaming logic. |
| **ML Model** | MediaPipe (BlazePose) | Infers 33 3D skeletal landmarks. |
| **Image Proc** | OpenCV | Frame capture, resizing, and overlay drawing. |
| **Math** | NumPy | Calculates Euclidean vectors and joint angles. |
| **Frontend** | Tailwind CSS | Responsive, modern UI with animations. |

---

## ⚙️ Installation & Setup

Follow these steps to run the project locally:

**1. Clone the Repository**
```bash
git clone [https://github.com/champion01-2003/ai-yoga-teacher.git](https://github.com/champion01-2003/ai-yoga-teacher.git)
cd ai-yoga-teacher

## create a virtual environment
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

 How It Works (The Algorithm
)Input: The webcam captures a frame.Landmark Extraction: MediaPipe detects 33 keypoints (Shoulders, Hips, Knees, Ankles, etc.)
.Geometry Logic: The system calculates the angle ($\theta$) at specific joints using the arctangent function:$$ \theta = \arctan2(y_3 - y_2, x_3 - x_2) - \arctan2(y_1 - y_2, x_1 - x_2)
 $$Threshold Comparison: The calculated angle is compared against known biomechanical constraints for the selected yoga pose.
Output: The frame is annotated with visual feedback and streamed back to the frontend.
🔮 Future ScopeMobile App: Porting the logic to React Native for iOS/Android
.Voice Assistant: Integrating WebSpeech API for auditory feedback
.Cloud Database: Saving user session data and progress history using Firebase.Medical Rehab: Adapting the angle detection for physiotherapy (e.g., knee recovery).
👨‍💻 Developed By Shikha Tiwari B.Tech Computer Science Engineering  3rd year
