import cv2
from cvzone.HandTrackingModule import HandDetector
import numpy as np
import math
import time
import os
# Initialize the webcam
cap = cv2.VideoCapture(0)
detector = HandDetector(maxHands=1)

# Parameters
offset = 20
imgSize = 300
folder = "data/EAT"
counter = 0

# Ensure the folder exists
if not os.path.exists(folder):
    os.makedirs(folder)

while True:
    success, img = cap.read()
    if not success:
        print("Failed to capture image")
        break

    hands, img = detector.findHands(img)

    if hands:
        hand = hands[0]
        x, y, w, h = hand['bbox']

        # Ensure cropping does not go out of frame boundaries
        y1, y2 = max(0, y - offset), min(img.shape[0], y + h + offset)
        x1, x2 = max(0, x - offset), min(img.shape[1], x + w + offset)

        imgCrop = img[y1:y2, x1:x2]

        if imgCrop.size == 0:
            print("Warning: Empty crop region detected!")
            continue

        # Create a white background
        imgWhite = np.ones((imgSize, imgSize, 3), np.uint8) * 255

        aspectRatio = h / w

        if aspectRatio > 1:  # Tall Image (Height > Width)
            k = imgSize / h
            widthCal = math.ceil(k * w)
            imgResize = cv2.resize(imgCrop, (widthCal, imgSize))

            # Adjust if widthCal is too large
            if widthCal > imgSize:
                widthCal = imgSize

            wGap = math.ceil((imgSize - widthCal) / 2)

            imgWhite[:, wGap:wGap + widthCal] = imgResize  # Centering horizontally

        else:  # Wide Image (Width > Height)
            k = imgSize / w
            hCal = math.ceil(k * h)
            imgResize = cv2.resize(imgCrop, (imgSize, hCal))

            # Adjust if hCal is too large
            if hCal > imgSize:
                hCal = imgSize

            hGap = math.ceil((imgSize - hCal) / 2)

            imgWhite[hGap:hGap + hCal, :] = imgResize  # Centering vertically

        # Show images
        cv2.imshow("ImageCrop", imgCrop)
        cv2.imshow("ImageWhite", imgWhite)

    cv2.imshow("Image", img)

    key = cv2.waitKey(1)
    
    # Save image when 's' is pressed
    if key == ord("s"):
        counter += 1
        img_path = os.path.join(folder, f"Image_{time.time()}.jpg")
        cv2.imwrite(img_path, imgWhite)
        print(f"Saved {img_path} - Count: {counter}")

    # Press 'q' to exit
    if key == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
