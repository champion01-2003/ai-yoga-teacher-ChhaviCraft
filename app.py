from flask import Flask, render_template, Response, request, jsonify
from flask_cors import CORS
import numpy as np
import mediapipe as mp
from utils import calculate_angle
import cv2
from pose_detector import PoseDetector
from trainer import YogaTrainer

app = Flask(__name__)
CORS(app)

detector = PoseDetector()
trainer = YogaTrainer()
current_pose_name = "warrior_ii"

def gen_frames():
    global current_pose_name
    cap = cv2.VideoCapture(0)
    
    while True:
        success, frame = cap.read()
        if not success:
            break
        
        frame = cv2.resize(frame, (1280, 720))
        frame = detector.find_pose(frame)
        lm_dict = detector.get_position(frame)
        
        if current_pose_name == "warrior_ii":
            frame = trainer.check_warrior_ii(frame, lm_dict)
            
        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

# --- THIS IS THE RESCUE PART ---
@app.route('/')
def index():
    return render_template('index.html') 
# -------------------------------

@app.route('/static_analysis')
def static_page():
    return render_template('static_analysis.html')

@app.route('/video_feed')
def video_feed():
    return Response(gen_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/set_pose', methods=['POST'])
def set_pose():
    global current_pose_name
    data = request.json
    current_pose_name = data['pose']
    return jsonify({"status": "success", "pose": current_pose_name})



@app.route('/analyze', methods=['POST'])
def analyze_image():
    if 'image' not in request.files:
        return jsonify({'error': 'No image uploaded'}), 400

    file = request.files['image']
    
    # 1. Convert uploaded file to OpenCV format
    np_img = np.frombuffer(file.read(), np.uint8)
    img = cv2.imdecode(np_img, cv2.IMREAD_COLOR)

    # 2. Process with MediaPipe
    # (We create a new instance here to avoid conflict with the video stream)
    mp_pose = mp.solutions.pose
    with mp_pose.Pose(static_image_mode=True, min_detection_confidence=0.5) as pose:
        results = pose.process(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))

        if not results.pose_landmarks:
            return jsonify({'error': 'No person detected'}), 400

        # 3. Extract Keypoints & Calculate Angles
        landmarks = results.pose_landmarks.landmark
        keypoints = []
        angles = {}

        # Map landmarks to a clean list
        for i, lm in enumerate(landmarks):
            name = mp_pose.PoseLandmark(i).name.lower()
            keypoints.append({
                'name': name,
                'x': lm.x, 
                'y': lm.y,
                'visibility': lm.visibility
            })

        # Calculate specific angles (Knees, Hips, Elbows)
        # We need the index map: 11=L_Shoulder, 23=L_Hip, 25=L_Knee, 27=L_Ankle, etc.
        
        # Left Knee Angle
        angles['left_knee'] = calculate_angle(
            [landmarks[23].x, landmarks[23].y], # Hip
            [landmarks[25].x, landmarks[25].y], # Knee
            [landmarks[27].x, landmarks[27].y]  # Ankle
        )
        
        # Right Knee Angle
        angles['right_knee'] = calculate_angle(
            [landmarks[24].x, landmarks[24].y],
            [landmarks[26].x, landmarks[26].y],
            [landmarks[28].x, landmarks[28].y]
        )

        # Left Hip Angle
        angles['left_hip'] = calculate_angle(
            [landmarks[11].x, landmarks[11].y], # Shoulder
            [landmarks[23].x, landmarks[23].y], # Hip
            [landmarks[25].x, landmarks[25].y]  # Knee
        )

        return jsonify({
            'keypoints': keypoints,
            'angles': angles
        })

if __name__ == '__main__':
    app.run(debug=True, port=5000)