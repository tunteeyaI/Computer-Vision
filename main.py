import cv2 #computer vision
#load the image
image=cv2.imread('image.png')
#resize the window
cv2.namedWindow('Resized Window',cv2.WINDOW_NORMAL)
#set the height and width
cv2.resizeWindow('Resized Window',600,600)
#display the image
cv2.imshow('Resizeed Window',image)
#keep the window open until a button is pressed
cv2.waitKey(0)
#destroy all the windows
cv2.destroyAllWindows()