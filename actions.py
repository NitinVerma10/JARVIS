import os
import webbrowser
import pyautogui
import time

def execute(command):

    if command.startswith("open_app"):
        app = command.split(":")[1].strip()

        if "chrome" in app:
            os.system("start chrome")
        elif "notepad" in app:
            os.system("notepad")
        else:
            os.system(f"start {app}")

        return f"Opening {app}"

    elif command.startswith("search_web"):
        query = command.split(":")[1].strip()
        webbrowser.open(f"https://www.google.com/search?q={query}")
        return "Searching on Google"

    elif command.startswith("type_text"):
        text = command.split(":")[1].strip()
        time.sleep(2)
        pyautogui.write(text)
        return "Typing text"
    
    elif command.startswith("general_answer"):
        answer = command.split(":")[1].strip()
        return answer 

    elif "shutdown" in command:
        os.system("shutdown /s /t 5")
        return "Shutting down"

    elif "restart" in command:
        os.system("shutdown /r /t 5")
        return "Restarting"

    return "Command not recognized"