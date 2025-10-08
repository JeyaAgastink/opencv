
import cv2 as cv
img = cv.imread(r"C:\Users\jeyaagastin\OneDrive\Desktop\Opencv\Resources\Pictures\cat.jpg")
cv.imshow("Cat",img)
cv.waitKey(0)


import cv2 as cv

capture = cv.VideoCapture(r"C:\Users\jeyaagastin\OneDrive\Desktop\Opencv\Resources\Videos\dog.mp4")
 
while True:
    isTrue, frame = capture.read()

    cv.imshow('video',frame)
    if cv.waitKey(20) & 0xff==ord('d'):
        break
capture.release()
cv.destroyAllWindows()
