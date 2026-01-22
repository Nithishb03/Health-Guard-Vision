import cv2
import mediapipe as mp
from pyfirmata import Arduino
import time

board = Arduino('COM3')
time.sleep(2)

led_pins = [2, 3, 4, 5]
for pin in led_pins:
    board.digital[pin].mode = 1

cap = cv2.VideoCapture(0)
wCam, hCam = 640, 480

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.8)
mp_draw = mp.solutions.drawing_utils

buttons = [
    ((50, 100), (150, 200)),
    ((200, 100), (300, 200)),
    ((350, 100), (450, 200)),
    ((500, 100), (600, 200))
]

button_states = [False]*4
last_toggle = [0]*4
delay_time = 0.5

while True:
    success, frame = cap.read()
    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    for i, btn in enumerate(buttons):
        color = (0,255,0) if button_states[i] else (0,0,255)
        cv2.rectangle(frame, btn[0], btn[1], color, -1)
        cv2.putText(frame, f"LED {i+1}", (btn[0][0]+20, btn[0][1]+50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2)

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            tip = hand_landmarks.landmark[8]
            x, y = int(tip.x * wCam), int(tip.y * hCam)

            for i, btn in enumerate(buttons):
                if btn[0][0] < x < btn[1][0] and btn[0][1] < y < btn[1][1]:
                    if time.time() - last_toggle[i] > delay_time:
                        button_states[i] = not button_states[i]
                        board.digital[led_pins[i]].write(button_states[i])
                        last_toggle[i] = time.time()

    cv2.imshow("Virtual Button Controller", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
board.exit()
