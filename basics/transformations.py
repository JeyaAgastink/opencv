import cv2 as cv
import numpy as np


#read image
img = cv.imread(r'C:\Users\jeyaagastin\OneDrive\Desktop\Opencv\Resources\Pictures\park.jpg')
cv.imshow('park', img)


#translation
def translate(img, x, y):
    transMat = np.float32([[1,0,x],[0,1,y]])
    dimensions = (img.shape[1],img.shape[0])
    return cv.warpAffine(img, transMat, dimensions)


# -x --> left
# -y --> up
# x --> right
# y --> down

translate = translate(img,-20,20 )
cv.imshow('translated', translate)


#rotation

def rotate(img, angle, rotPoint=None):
    (height,width) = img.shape[:2]

    if rotPoint is None:
        rotPoint = (width//2,height//2)
    
    rotMat = cv.getRotationMatrix2D(rotPoint, angle, 1.0)
    dimensions = (width,height)

    return cv.warpAffine(img, rotMat, dimensions)

rotated = rotate(img, -45)
cv.imshow('Rotated', rotated)



rotated_rotated = rotate(img, -90)
cv.imshow('Rotated Rotated', rotated_rotated)

# Resizing
resized = cv.resize(img, (500,500), interpolation=cv.INTER_CUBIC)
cv.imshow('Resized', resized)

# Flipping
flip = cv.flip(img, -1)
cv.imshow('Flip', flip)

# Cropping
cropped = img[200:, 300:]
cv.imshow('Cropped', cropped)


cv.waitKey(0)