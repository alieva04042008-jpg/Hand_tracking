import cv2
import time
import mediapipe 

cap = cv2.VideoCapture("/dev/video0", cv2.CAP_V4L2)

cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*"MJPG"))
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 800)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 600)
cap.set(cv2.CAP_PROP_FPS, 20)
cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

cv2.namedWindow("camera", cv2.WINDOW_NORMAL)
cv2.resizeWindow("camera", 800, 600)

while True:
    success, img = cap.read()

    if not success:
        print("not working bro")
        break

    cv2.imshow("camera", img)

    
    cv2.waitKey(1) 
    
    if cv2.getWindowProperty("camera", cv2.WND_PROP_VISIBLE) < 1:
        break

cap.release()
cv2.destroyAllWindows()

