import pyautogui
import cv2
import numpy as np
import time
import tkinter as tk
from tkinter import messagebox

# --- Global Control Flags ---
is_recording = True
show_preview = True

def stop_recording():
    global is_recording
    is_recording = False

def toggle_preview():
    global show_preview
    show_preview = not show_preview
    if show_preview:
        cv2.namedWindow("Live Preview", cv2.WINDOW_NORMAL)
        cv2.resizeWindow("Live Preview", 480, 270)
        btn_hide.config(text="Hide Preview")
    else:
        cv2.destroyWindow("Live Preview")
        btn_hide.config(text="Show Preview")

# --- Initialize Control Window (Tkinter) ---
root = tk.Tk()
root.title("Recorder Control")
root.geometry("250x120")
root.attributes("-topmost", True)  # Keep window on top

# Control Buttons
btn_stop = tk.Button(root, text="Stop Recording", command=stop_recording, bg="red", fg="white", font=("Arial", 10, "bold"), height=2, width=20)
btn_stop.pack(pady=5)

btn_hide = tk.Button(root, text="Hide Preview", command=toggle_preview, bg="gray", font=("Arial", 10), height=1, width=20)
btn_hide.pack(pady=5)

# --- Initialize Video Recording ---
screen_size = pyautogui.size()
resolution = (screen_size.width, screen_size.height)
codec = cv2.VideoWriter_fourcc(*"XVID")
filename = "Recording.avi"
fps = 15.0
prev_time = 0

out = cv2.VideoWriter(filename, codec, fps, resolution)

# Create the initial preview window
cv2.namedWindow("Live Preview", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Live Preview", 480, 270)

print("--- Recording Started with Control Panel ---")

try:
    while is_recording:
        # Update Tkinter GUI events
        root.update()

        # Frame rate management
        time_elapsed = time.time() - prev_time

        if time_elapsed > 1.0 / fps:
            prev_time = time.time()

            # Capture screen
            img = pyautogui.screenshot()
            frame = np.array(img)
            frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

            # Write frame
            out.write(frame)
            
            # Show/Hide Preview based on flag
            if show_preview:
                cv2.imshow('Live Preview', frame)
                # Still check waitKey to process CV events, but ignore 'q'
                if cv2.waitKey(1) == ord('q'):
                    is_recording = False
        else:
            time.sleep(0.01)

except Exception as e:
    print(f"Error: {e}")
finally:
    # Always release resources
    out.release()
    cv2.destroyAllWindows()
    root.destroy()
    print(f"--- Recording Saved as {filename} ---")
