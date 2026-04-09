import cv2
import numpy as np

def apply_filter(image, ftype):
    image = image.copy()

    if ftype == "red_tint":
        image[:, :, 0] = image[:, :, 1] = 0
    elif ftype == "green_tint":
        image[:, :, 0] = image[:, :, 2] = 0
    elif ftype == "blue_tint":
        image[:, :, 2] = image[:, :, 1] = 0
    elif ftype == "sobel":
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        Sobel_x = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
        Sobel_y = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
        Sobel = cv2.bitwise_or(Sobel_x.astype("uint8"), Sobel_y.astype("uint8"))
        image = cv2.cvtColor(Sobel, cv2.COLOR_GRAY2BGR)
    elif ftype == "canny":
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        can = cv2.Canny(gray, 100, 200)
        image = cv2.cvtColor(can, cv2.COLOR_GRAY2BGR)
    elif ftype == "cartoon":
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        gray = cv2.medianBlur(gray, 5)
        edges = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, 9, 9)
        color = cv2.bilateralFilter(image, 9, 300, 300)
        image = cv2.bitwise_and(color, color, mask=edges)
    return image

def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error : could not open camera")
        return

    ftype = "original"
    print("Red - r \nGreen - g \n Blue - b \nSobel - s \ncanny - c \ncartoon - t \nQuit - q")

    while True:
        ret, frame = cap.read()
        if not ret():
            print("Error : could not capture image")
            break

        out = apply_filter(frame, ftype)
        cv2.imshow("Filter", out)
        key = cv2.waitKey(1) & 0xFF
        
        if key == ord("r"):
            ftype = "red_tint"
        elif key == ord("g"):
            ftype = "green_tint"
        elif key == ord("b"):
            ftype = "blue_tint"
        elif key == ord("s"):
            ftype = "sobel"
        elif key == ord("c"):
            ftype = "canny"
        elif key == ord("t"):
            ftype = "cartoon"
        elif key == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
