import cv2

img = cv2.imread("photo.jpg")

if img is None:
    print("Image not found")
else:
    roi = img[50:200, 50:200]

    copied = roi.copy()

    img[250:400, 250:400] = copied

    cv2.imshow("Original and Pasted Image", img)
    cv2.imshow("Cropped Image", roi)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
