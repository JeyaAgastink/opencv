import cv2 as cv
import numpy as np


blank = np.zeros((500,500,3), dtype='uint8')
cv.imshow('blank',blank)


#color change 
#blank[:] = 0,255,0
#cv.imshow('red', blank)


#change color and dimension
#blank[200:300,300:400] = 0,0,255
#cv.imshow('red',blank)

#draw rectangle 
#cv.rectangle(blank, (0,0), (250,250), (0,255,0), thickness=2)#we can use -1
#we can use 
cv.rectangle(blank, (0,0), (blank.shape[1]//2, blank.shape[0]//2),(0,255,0),thickness=-1)
cv.imshow('rectangle', blank)


#draw circle
cv.circle(blank, (blank.shape[1]//2, blank.shape[0]//2),  40, (0,0,255), thickness=3)
cv.imshow('circle', blank)

#draw line
cv.line(blank, (100,250), (300,500), (255,255,255),  thickness=3)
cv.imshow('line',blank)

#write text in image
cv.putText(blank, 'helllo', (250,250), cv.FONT_HERSHEY_TRIPLEX, 1.0, (0,255,0), 2)
cv.imshow('text', blank)


cv.waitKey(0)