import cv2
import controller as cnt
from cvzone.HandTrackingModule import HandDetector

# Initialize Hand Detector
detector = HandDetector(detectionCon=0.8, maxHands=1)

# Start webcam
video = cv2.VideoCapture(0)

while True:
    ret, frame = video.read()
    frame = cv2.flip(frame, 1)

    hands, img = detector.findHands(frame)

    if hands:
        lmList = hands[0]
        fingerUp = detector.fingersUp(lmList)

        print(fingerUp)
        cnt.led(fingerUp)

        count = fingerUp.count(1)
        cv2.putText(frame, f'Finger Count: {count}', (20, 460),
                    cv2.FONT_HERSHEY_COMPLEX, 1, (255, 255, 255), 2)

    cv2.imshow("Health Guard Vision - Hand Tracking", frame)

    if cv2.waitKey(1) & 0xFF == ord('k'):
        break

video.release()
cv2.destroyAllWindows()
