from voice import speak, listen
from brain import decide_action
from actions import execute
from utils import get_weather
from datetime import datetime
import os

def jarvis():

    speak("Jarvis is now online")

    while True:
        command = listen()

        if command == "":
            continue

        print("You:", command)

        # ================= EXIT =================
        if any(word in command for word in ["exit", "stop", "quit"]):
            speak("Goodbye")
            break

        # ================= WEATHER =================
        if "weather" in command:
            speak(get_weather())
            continue

        # ================= TIME =================
        if "time" in command:
            current_time = datetime.now().strftime("%H:%M")
            speak(f"The time is {current_time}")
            continue

        # ================= DATE =================
        if "date" in command:
            current_date = datetime.now().strftime("%d %B %Y")
            speak(f"Today's date is {current_date}")
            continue

        # ================= OPEN FOLDER =================
        if "open downloads" in command:
            os.startfile("C:\\Users\\YASH\\Downloads")
            speak("Opening downloads")
            continue

        if "open desktop" in command:
            os.startfile("C:\\Users\\YASH\\Desktop")
            speak("Opening desktop")
            continue

        # ================= SYSTEM INFO =================
        if "battery" in command:
            import psutil
            battery = psutil.sensors_battery()
            speak(f"Battery is at {battery.percent} percent")
            continue

        # ================= VOLUME CONTROL =================
        import pyautogui

        if "volume up" in command:
            pyautogui.press("volumeup")
            speak("Volume increased")
            continue

        if "volume down" in command:
            pyautogui.press("volumedown")
            speak("Volume decreased")
            continue

        if "mute" in command:
            pyautogui.press("volumemute")
            speak("Muted")
            continue

        # ================= WINDOW CONTROL =================
        if "close window" in command:
            pyautogui.hotkey("alt", "f4")
            speak("Closing window")
            continue

        if "switch window" in command:
            pyautogui.hotkey("alt", "tab")
            speak("Switching window")
            continue

        # ================= SCREENSHOT =================
        if "screenshot" in command:
            screenshot = pyautogui.screenshot()
            screenshot.save("screenshot.png")
            speak("Screenshot taken")
            continue

        # ================= LOCK PC =================
        if "lock" in command:
            os.system("rundll32.exe user32.dll,LockWorkStation")
            speak("Locking system")
            continue

        # ================= OFFLINE BRAIN =================
        action = decide_action(command)
        print("Offline Decision:", action)

        # ================= EXECUTE =================
        try:
            result = execute(action)
        except Exception as e:
            print("Error:", e)
            result = "Something went wrong"

        speak(result)


if __name__ == "__main__":
    jarvis()