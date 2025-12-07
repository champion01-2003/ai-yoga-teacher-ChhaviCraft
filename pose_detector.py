import mediapipe as mp
import cv2

class PoseDetector:
    def __init__(self):
        self.mp_pose = mp.solutions.pose
        self.pose = self.mp_pose.Pose(
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
        self.mp_drawing = mp.solutions.drawing_utils

    def find_pose(self, img, draw=True):
        """
        Processes the image and finds the pose landmarks.
        """
        # Convert BGR to RGB for MediaPipe
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        self.results = self.pose.process(img_rgb)

        # Draw landmarks on the image if requested
        if self.results.pose_landmarks and draw:
            self.mp_drawing.draw_landmarks(
                img, 
                self.results.pose_landmarks, 
                self.mp_pose.POSE_CONNECTIONS
            )
        return img

    def get_position(self, img):
        """
        Returns a dictionary of landmark coordinates.
        Key: Landmark Name (e.g., 'left_knee'), Value: [x, y]
        """
        lm_dict = {}
        if self.results.pose_landmarks:
            for id, lm in enumerate(self.results.pose_landmarks.landmark):
                h, w, c = img.shape
                # Convert normalized coordinates (0.0-1.0) to pixel coordinates
                cx, cy = int(lm.x * w), int(lm.y * h)
                
                # Map MediaPipe IDs to readable names (subset for Yoga)
                if id == 11: lm_dict['left_shoulder'] = [cx, cy]
                elif id == 12: lm_dict['right_shoulder'] = [cx, cy]
                elif id == 23: lm_dict['left_hip'] = [cx, cy]
                elif id == 24: lm_dict['right_hip'] = [cx, cy]
                elif id == 25: lm_dict['left_knee'] = [cx, cy]
                elif id == 26: lm_dict['right_knee'] = [cx, cy]
                elif id == 27: lm_dict['left_ankle'] = [cx, cy]
                elif id == 28: lm_dict['right_ankle'] = [cx, cy]
        
        return lm_dict