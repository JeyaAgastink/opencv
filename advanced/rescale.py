import cv2 as cv



def rescaleFrame(frame, scale=0.75):
    width  = int(frame.shape[1] * scale)
    height  = int(frame.shape[0] * scale)
    dimension = (width,height)

    return cv.resize(frame ,dimension, interpolation=cv.INTER_AREA)

#img = cv.imread(r"C:\Users\jeyaagastin\OneDrive\Desktop\Opencv\Resources\Pictures\cat.jpg")

#img_resized = rescaleFrame(img, scale=0.5)

#cv.imshow("Cat",img)
#cv.imshow('resized_img',img_resized)
#cv.waitKey(0)

def changeRes(width,height):
    #for live video 
    capture.set(3,width)
    capture.set(4,height)

#reading video
capture = cv.VideoCapture(r"C:\Users\jeyaagastin\OneDrive\Desktop\Opencv\Resources\Videos\dog.mp4")

while True:
    isTrue, frame = capture.read()
    frame_resized = rescaleFrame(frame, scale=0.5)
    

    cv.imshow('video',frame)
    cv.imshow('resized',frame_resized)

    if cv.waitKey(20) & 0xFF==ord('d'):
        break