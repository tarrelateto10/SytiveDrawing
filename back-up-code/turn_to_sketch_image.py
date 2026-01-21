import cv2

# 1. Read the image
# Make sure to replace 'photo.jpg' with the actual path to your image file
image = cv2.imread('Gemini_Generated_Image_ckrxpnckrxpnckrx.png') 

# 2. Convert to Grayscale
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# 3. Invert the grayscale image
inverted_image = 255 - gray_image

# 4. Blur the inverted image (Gaussian Blur)
# The kernel size (e.g., (111, 111)) controls the level of blur/detail in the sketch.
blurred_image = cv2.GaussianBlur(inverted_image, (111, 111), 0)

# 5. Create the sketch by blending (dividing) the grayscale image with the inverted-blurred image
inverted_blurred = 255 - blurred_image
sketch_image = cv2.divide(gray_image, inverted_blurred, scale=256.0)

# Optional: Display the original and sketch image
cv2.imshow("Original Image", image)
cv2.imshow("Pencil Sketch", sketch_image)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Optional: Save the sketch image
cv2.imwrite('pencil_sketch.png', sketch_image)