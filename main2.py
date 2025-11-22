import cv2
#load the image
image=cv2.imread('image.png')
#convert the image to grayscale
gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
#display the image
cv2.imshow('Hibiscus picture',gray)
cv2.waitKey(0)
#destroy all windows
cv2.destroyAllWindows()