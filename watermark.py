import cv2



image = cv2.imread("egypt.jpg")

print(image.shape[:2])


# We will calculate the region of interest
# by slicing the pixels of the image
# roi = image[100 : 500, 200 : 700]
# cv2.imshow("ROI", roi)
# cv2.waitKey(5)

# ###### show the whole image 
# cv2.imshow('egypt.py',image)
# cv2.waitKey(0)


# We are copying the original image,
# as it is an in-place operation.
output = image.copy()

# Using the rectangle() function to create a rectangle.
rectangle = cv2.rectangle(output, (100, 100),
                        (900, 200), (255, 0, 0), 2)

# Adding the text using putText() function
text = cv2.putText(output, 'Mina Emad', (150, 200),
                cv2.FONT_HERSHEY_SIMPLEX, 4, (255, 255, 0), 2)

cv2.imshow('mina',output)
cv2.waitKey(0)