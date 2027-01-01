import cv2

img = cv2.imread("photo.jpg")

if img is None:
    print("Image not found")
else:
    watermark = "COPYRIGHT"

    cv2.putText(img, watermark, (50, 100),
                cv2.FONT_HERSHEY_SIMPLEX,
                2, (0, 0, 255), 3)

    cv2.imshow("Watermarked Image", img)

    cv2.imwrite("watermarked.jpg", img)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
