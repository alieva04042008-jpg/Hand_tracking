import cv2
import time
import mediapipe as md

cap = cv2.VideoCapture(0, cv2.CAP_V4L2)
while True:
    suc, img = cap.read()
    
    if not suc:
        print("didnt work")
        break
        
    
    cv2.imshow("Image", img)
    cv2.waitKey(1)