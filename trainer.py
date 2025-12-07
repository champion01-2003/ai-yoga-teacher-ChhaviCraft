import cv2
import numpy as np
from utils import calculate_angle

class YogaTrainer:
    def __init__(self):
        self.feedback = "Select a Pose"

    def check_pose(self, pose_name, img, lm_dict):
        """
        Routes the user's selection to the correct logic function.
        """
        if not lm_dict:
            return img

        if pose_name == "warrior_i":
            return self.check_warrior_i(img, lm_dict)
        elif pose_name == "tree":
            return self.check_tree(img, lm_dict)
        elif pose_name == "cobra":
            return self.check_cobra(img, lm_dict)
        elif pose_name == "forward_bend":
            return self.check_forward_bend(img, lm_dict)
        elif pose_name == "savasana":
            return self.check_savasana(img, lm_dict)
        else:
            return img

    # ================= 1. STANDING: WARRIOR I =================
    # Criteria: Lunge (Knee ~90), Back Leg Straight, Arms Overhead
    def check_warrior_i(self, img, lm_dict):
        # 1. Check Lunge (Left or Right)
        left_knee = calculate_angle(lm_dict['left_hip'], lm_dict['left_knee'], lm_dict['left_ankle'])
        right_knee = calculate_angle(lm_dict['right_hip'], lm_dict['right_knee'], lm_dict['right_ankle'])
        
        # Assume front leg is the one bent more
        if left_knee < 140:
            lunge_angle = left_knee
            focus_point = lm_dict['left_knee']
        else:
            lunge_angle = right_knee
            focus_point = lm_dict['right_knee']

        # 2. Check Arms (Should be raised high)
        # Angle: Hip -> Shoulder -> Elbow (Should be ~180 if arms are straight up)
        left_arm = calculate_angle(lm_dict['left_hip'], lm_dict['left_shoulder'], lm_dict['left_elbow'])
        right_arm = calculate_angle(lm_dict['right_hip'], lm_dict['right_shoulder'], lm_dict['right_elbow'])
        arms_up = left_arm > 150 and right_arm > 150

        if 85 < lunge_angle < 135:
            if arms_up:
                self.feedback = "Warrior I: Perfect!"
                color = (0, 255, 0)
            else:
                self.feedback = "Raise Arms Higher"
                color = (0, 255, 255) # Yellow warning
        elif lunge_angle < 85:
            self.feedback = "Don't overextend knee"
            color = (0, 0, 255)
        else:
            self.feedback = "Sink deeper into lunge"
            color = (0, 0, 255)

        cv2.putText(img, f"Knee: {int(lunge_angle)}", tuple(focus_point), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
        self.draw_feedback(img, color)
        return img

    # ================= 2. BALANCING: TREE POSE =================
    def check_tree(self, img, lm_dict):
        left_knee = calculate_angle(lm_dict['left_hip'], lm_dict['left_knee'], lm_dict['left_ankle'])
        right_knee = calculate_angle(lm_dict['right_hip'], lm_dict['right_knee'], lm_dict['right_ankle'])
        
        # One leg straight (>165), One leg bent (<120)
        left_straight = left_knee > 165
        right_bent = right_knee < 120
        
        right_straight = right_knee > 165
        left_bent = left_knee < 120

        if (left_straight and right_bent) or (right_straight and left_bent):
            self.feedback = "Tree Pose: Balanced!"
            color = (0, 255, 0)
        else:
            self.feedback = "Foot on thigh, one leg straight"
            color = (0, 0, 255)

        self.draw_feedback(img, color)
        return img

    # ================= 3. BACKBEND: COBRA POSE =================
    # Criteria: Legs on floor, Chest lifted.
    def check_cobra(self, img, lm_dict):
        # In Cobra, Hips are on the ground (high Y value because Y increases downwards)
        # Shoulders are lifted (low Y value)
        
        # Check angle of spine: Knee -> Hip -> Shoulder
        # This angle should be obtuse (>100) as you arch back
        left_spine = calculate_angle(lm_dict['left_knee'], lm_dict['left_hip'], lm_dict['left_shoulder'])
        
        if 110 < left_spine < 160:
            self.feedback = "Cobra: Good arch!"
            color = (0, 255, 0)
        elif left_spine > 160:
            self.feedback = "Lift chest higher"
            color = (0, 0, 255)
        else:
            self.feedback = "Too much arch (Safety)"
            color = (0, 0, 255)

        cv2.putText(img, f"Arch: {int(left_spine)}", tuple(lm_dict['left_hip']), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
        self.draw_feedback(img, color)
        return img

    # ================= 4. SEATED: FORWARD BEND =================
    # Criteria: Legs straight, Torso folded close to legs
    def check_forward_bend(self, img, lm_dict):
        # Hip Angle (Shoulder - Hip - Knee) should be small (<90)
        hip_angle = calculate_angle(lm_dict['left_shoulder'], lm_dict['left_hip'], lm_dict['left_knee'])
        # Knee Angle should be straight (~180)
        knee_angle = calculate_angle(lm_dict['left_hip'], lm_dict['left_knee'], lm_dict['left_ankle'])

        if knee_angle > 160: # Legs straight
            if hip_angle < 60:
                self.feedback = "Excellent Flexibility!"
                color = (0, 255, 0)
            elif hip_angle < 100:
                self.feedback = "Lean forward more"
                color = (0, 255, 255)
            else:
                self.feedback = "Keep back straight"
                color = (0, 0, 255)
        else:
            self.feedback = "Straighten Legs"
            color = (0, 0, 255)
            
        cv2.putText(img, f"Hip: {int(hip_angle)}", tuple(lm_dict['left_hip']), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
        self.draw_feedback(img, color)
        return img

    # ================= 5. RESTORATIVE: SAVASANA =================
    # Criteria: Lying flat. Shoulder, Hip, Knee, Ankle all roughly same Y-coordinate.
    def check_savasana(self, img, lm_dict):
        # Y-coordinates (vertical height)
        shoulder_y = lm_dict['left_shoulder'][1]
        hip_y = lm_dict['left_hip'][1]
        knee_y = lm_dict['left_knee'][1]
        ankle_y = lm_dict['left_ankle'][1]

        # Calculate variance (how different are the heights?)
        # If variance is low, body is flat horizontal
        heights = [shoulder_y, hip_y, knee_y, ankle_y]
        variance = np.var(heights)

        # Threshold depends on camera distance, but typically < 500 for flat
        if variance < 800: 
            self.feedback = "Savasana: Relax..."
            color = (0, 255, 0)
        else:
            self.feedback = "Lie flat on ground"
            color = (0, 0, 255)
            
        self.draw_feedback(img, color)
        return img

    def draw_feedback(self, img, color):
        cv2.rectangle(img, (0, 0), (450, 60), (0, 0, 0), -1)
        cv2.putText(img, self.feedback, (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)