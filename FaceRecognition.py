import cv2
from datetime import datetime


face_classifier = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

cap = cv2.VideoCapture(0)
recColor =(0,0,0)

def detect_bouncing_box(vid):
    mitsos = cv2.cvtColor(vid, cv2.COLOR_BGR2GRAY)
    #mitsos = cv2.flip(mitsos, 1)
    faces = face_classifier.detectMultiScale(mitsos, 1.1, 5, minSize=(40, 40))
    print("Faces: ", len(faces))

    for (x,y,w,h) in faces:
        cv2.rectangle(vid, (x,y), (x+w,y+h), recColor, 2 )
    return faces


while True:
    ok, frame = cap.read()
    if not ok:
        break

    faces = detect_bouncing_box(frame)

    face_count=len(faces)
    cv2.imshow("Webcam", frame)
    cv2.putText(frame, f"Faces: {face_count}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    key = cv2.waitKey(1)
    if key % 256 == 27:  # esc button
     break
    elif key % 256 == ord('b'):  # red
        recColor = (255,0,0)
    elif key % 256 == ord('r'):
        recColor = (0,0,255)
    elif key % 256 == ord('g'):
        recColor = (0,255,0)
    elif key % 256 == ord('c'):
        recColor = (255,255,0)
    elif key % 256 == ord(' '):
        print("space was pressed")
        now = datetime.now()
        igmName = "frame_at_time"+str(now.hour)+"_"+str(now.minute)+"_"+str(now.second)+".png"
        cv2.imwrite(igmName, frame)
        print("Saved to: "+igmName)




cap.release()
cv2.destroyAllWindows()