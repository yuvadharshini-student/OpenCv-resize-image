import cv2
import imutils

img=cv2.imread('apple.png')

resizedImg= imutils.resize(img,width=100)

cv2.imshow('originalImage2.jpg',img)
cv2.imshow('resized.jpg',resizedImg)

cv2.imwrite('resizedImage2.jpg',resizedImg)
