import cv2

print("Attempting to open camera...")
cap = cv2.VideoCapture(0) # Try 0, then 1 if this fails

if not cap.isOpened():
    print("❌ ERROR: Could not open camera. Is it used by another app?")
else:
    print("✅ SUCCESS: Camera found! Press 'q' to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        print("❌ Error: Can't receive frame (stream end?). Exiting ...")
        break
    cv2.imshow('Camera Test', frame)
    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()