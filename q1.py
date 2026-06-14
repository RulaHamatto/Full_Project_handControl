import cv2
from cvzone.HandTrackingModule import HandDetector
import serial
import time

ARDUINO_PORT = 'COM5'
BAUD_RATE = 9600

ser = serial.Serial(ARDUINO_PORT, BAUD_RATE, timeout=1)
time.sleep(2)

cap = cv2.VideoCapture(0)
detector = HandDetector(detectionCon=0.8, maxHands=1)

while True:
    success, img = cap.read()
    hands, img = detector.findHands(img)

    fingers_up = 0

    if hands:
        hand = hands[0]
        fingers = detector.fingersUp(hand)
        fingers_up = sum(fingers)

        cv2.putText(img, str(fingers_up), (50, 100),
                    cv2.FONT_HERSHEY_SIMPLEX, 3, (0, 255, 0), 5)

    ser.write(f"{fingers_up}\n".encode())

    cv2.imshow("Hand", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
ser.close()