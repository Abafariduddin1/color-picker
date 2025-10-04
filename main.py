import cv2
import numpy

colorimg = cv2.imread("L.13/colorg.png")

def showcolor(event,x,y,flags,param):
    if event == cv2.EVENT_LBUTTONDOWN:
        r,g,b = colorimg[x,y]
        print(f"cordinates:{x},{y}--color:{b},{g},{r}")
        h,s,v = cv2.cvtColor(numpy.uint8([[[r,g,b]]]),cv2.COLOR_BGR2HSV)[0][0]
        template = numpy.zeros((300,500,3),dtype=numpy.uint8)
        template[:]=r,g,b
        cv2.putText(template,f"R,G,B:{r},{g},{b}",(20,100),cv2.FONT_HERSHEY_DUPLEX,1,(0,0,0),2)
        cv2.putText(template,f"HSV:{h},{s},{v}",(20,250),cv2.FONT_HERSHEY_COMPLEX,1,(0,0,0),2)
        cv2.imshow("Screen",template)

    

cv2.imshow("screen",colorimg)
cv2.setMouseCallback("screen",showcolor)
cv2.waitKey(0)

