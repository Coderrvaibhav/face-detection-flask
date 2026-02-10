import cv2
import os

# load cascade
face_cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

def detect_faces(image_path):

    img = cv2.imread(image_path)

    if img is None:
        return None

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.3,
        minNeighbors=5,
        minSize=(30, 30)
    )

    # draw rectangle
    for (x, y, w, h) in faces:
        cv2.rectangle(img, (x, y), (x+w, y+h), (0,255,0), 2)

    output_path = os.path.join("static", "output.jpg")
    cv2.imwrite(output_path, img)

    return output_path
