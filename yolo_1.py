from ultralytics import YOLO
import cv2

model = YOLO('yolov8n-seg.pt')

cam = cv2.VideoCapture(0)

while True:
    ret, frame = cam.read()
    
    if not ret:
        break

    results = model.predict(frame)

    img = results[0].plot()

    cv2.imshow("Detection", img)

    # Press 'q' to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()