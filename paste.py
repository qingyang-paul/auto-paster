import threading
import time
import tkinter as tk
import pyautogui
import subprocess
running = False
stop_program = False

pyautogui.PAUSE = 0.02

def paste_once():
    subprocess.run([
        "osascript",
        "-e",
        'tell application "System Events" to keystroke "v" using command down'
    ], check=False)

def leave_edit_mode():
    pyautogui.press("esc")
    time.sleep(0.3)



def worker():
    global running, stop_program
    while not stop_program:
        if running:
            try:
                leave_edit_mode()
                paste_once()
                time.sleep(0.06)
                leave_edit_mode()
                time.sleep(0.08)
            except Exception as e:
                print("worker error:", e)
                time.sleep(0.3)
        else:
            time.sleep(0.05)

def toggle_running():
    global running
    running = not running
    status_var.set(f"状态: {'运行中' if running else '已停止'}")
    toggle_btn.config(text="Stop" if running else "Start")

def quit_program():
    global stop_program, running
    running = False
    stop_program = True
    root.destroy()

root = tk.Tk()
root.title("Paste Controller")
root.geometry("240x120")
root.attributes("-topmost", True)

status_var = tk.StringVar(value="状态: 已停止")

status_label = tk.Label(root, textvariable=status_var, font=("Arial", 12))
status_label.pack(pady=10)

toggle_btn = tk.Button(root, text="Start", width=12, command=toggle_running)
toggle_btn.pack(pady=5)

quit_btn = tk.Button(root, text="Quit", width=12, command=quit_program)
quit_btn.pack(pady=5)

threading.Thread(target=worker, daemon=True).start()

print("先手动点中起始单元格，然后点击小窗口里的 Start")
root.mainloop()