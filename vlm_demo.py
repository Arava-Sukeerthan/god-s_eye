from transformers import BlipProcessor, BlipForConditionalGeneration
from PIL import Image
import torch
import cv2
import pyttsx3
import time

print("🚀 Initializing God's Eye VLM... Please wait")

# Load BLIP VLM - Part of the 'Keras functional API' training pipeline
processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")

device = "cpu"
model.to(device)

print("✅ VLM Loaded Successfully")

# Camera Setup with CAP_DSHOW for Windows driver stability
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    cap = cv2.VideoCapture(1, cv2.CAP_DSHOW)
    if not cap.isOpened():
        print("❌ Camera Error.")
        exit()

last_analysis_time = 0
print("📸 Camera Live. System will update every 15 seconds.")

while True:
    ret, frame = cap.read()
    if not ret: break

    # UI Overlay for the Evaluation Phase
    cv2.putText(frame, "GOD'S EYE: MONITORING (15s Loop)", (10, 30), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    cv2.imshow("Vision-For-Blind Demo", frame)

    current_time = time.time()

    # --- UPDATED TO 15 SECONDS ---
    if current_time - last_analysis_time > 15:
        image = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        inputs = processor(image, return_tensors="pt").to(device)

        # Generate a descriptive caption
        out = model.generate(**inputs, max_new_tokens=30) 
        caption = processor.decode(out[0], skip_special_tokens=True)
        caption_lower = caption.lower()

        # Multi-Alert Reasoning Layer
        alerts = []
        if "wall" in caption_lower:
            alerts.append("Caution: Wall.")
        if "person" in caption_lower or "man" in caption_lower:
            alerts.append("Person detected.")
        if "door" in caption_lower:
            alerts.append("Doorway nearby.")
            
        # Combine alerts with full environmental context
        if alerts:
            speak_text = f"{' '.join(alerts)} Scene description: {caption}"
        else:
            speak_text = f"Environmental update: {caption}"

        print(f"🧠 AI Context: {speak_text}")

        # REFRESHED VOICE ENGINE: Prevents SAPI5 from hanging
        try:
            temp_engine = pyttsx3.init('sapi5')
            temp_engine.setProperty('rate', 165)
            temp_engine.say(speak_text)
            temp_engine.runAndWait()
            del temp_engine # Memory cleanup for Edge Deployment
        except Exception as e:
            print(f"Voice Error: {e}")

        last_analysis_time = current_time

    if cv2.waitKey(1) == 27: break

cap.release()
cv2.destroyAllWindows()