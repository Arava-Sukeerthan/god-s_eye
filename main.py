from ultralytics import YOLO
import cv2
import pyttsx3
import time
import threading
from playsound import playsound

# ---------------- 1. SETUP ----------------
model = YOLO("yolov8n.pt")

# Global variables for timing and coordination
last_detected_text = "System is active."
last_speech_time = 0
last_alert_time = 0
frame_skip_count = 0

# ---------------- 2. THE SPEECH FUNCTION ----------------
# We initialize a FRESH engine inside the thread every time.
# This is the "secret sauce" to prevent pyttsx3 from freezing!
def speak_now(text_to_say):
    try:
        temp_engine = pyttsx3.init()
        temp_engine.setProperty('rate', 160)
        temp_engine.say(text_to_say)
        temp_engine.runAndWait()
        temp_engine.stop() # Cleanly release the engine
    except Exception as e:
        print(f"Speech error: {e}")

# ---------------- 3. MAIN CAMERA LOOP ----------------
def cam():
    global last_detected_text, last_speech_time, last_alert_time, frame_skip_count

    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    print("🚀 GOD'S EYE IS LIVE! Press ESC to stop.")

    while True:
        ret, frame = cap.read()
        if not ret: break

        frame_skip_count += 1
        
        # ⚡ OPTIMIZATION: Process AI every 5th frame to stop terminal spam
        if frame_skip_count % 5 == 0:
            results = model(frame)
            detected = False
            is_close = False

            for r in results:
                if len(r.boxes) > 0:
                    # Focus on the most important (largest/first) object
                    box = r.boxes[0]   
                    detected = True
                    label = model.names[int(box.cls[0])]
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    box_area = (x2 - x1) * (y2 - y1)
                    
                    # Direction Logic (Center of object)
                    obj_x = (x1 + x2) // 2
                    if obj_x < 213:
                        direction = "on your left"
                    elif obj_x > 426:
                        direction = "on your right"
                    else:
                        direction = "straight ahead"

                    # Distance Alert (Area threshold)
                    if box_area > 120000:
                        is_close = True
                        last_detected_text = f"Stop! {label} {direction} is very close."
                    else:
                        last_detected_text = f"{label} detected {direction}."

            if not detected:
                last_detected_text = "Path is clear."

            current_time = time.time()

            # 🔊 BEEP logic (Every 2 seconds if too close)
            if is_close and (current_time - last_alert_time > 2):
                # Ensure you have your mp3 in the same folder!
                threading.Thread(target=playsound, args=("liecio-alert-109578.mp3",), daemon=True).start()
                last_alert_time = current_time 

            # 🗣 SPEECH logic (Repeating every 5 seconds)
            if current_time - last_speech_time > 5:
                print(f"🎤 VOICE OUTPUT: {last_detected_text}")
                # We start a NEW thread so the camera window doesn't freeze
                t = threading.Thread(target=speak_now, args=(last_detected_text,))
                t.start()
                last_speech_time = current_time

        cv2.imshow("Gods Eye", frame)
        if cv2.waitKey(1) & 0xFF == 27: break # ESC key to quit

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    cam()