import tkinter as tk
from tkinter import ttk
import winsound
import threading
import ttkbootstrap as tb
from ttkbootstrap.constants import *

class BreakTimerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Break Timer ⏰")
        self.root.geometry("400x300")
        self.root.resizable(False, False)
        self.root.attributes("-topmost", True)

        self.current_minutes = 30
        self.timer_id = None
        self.stop_alarm_flag = [True]
        self.running = False
        self.seconds_left = 0

        # Timer Display
        self.timer_label = ttk.Label(self.root, text="30:00", font=("Segoe UI", 36, "bold"))
        self.timer_label.pack(pady=20)

        # Entry
        frame = ttk.Frame(self.root)
        frame.pack(pady=5)
        ttk.Label(frame, text="Minutes:").pack(side="left")
        self.entry = ttk.Entry(frame, width=5, justify="center")
        self.entry.insert(0, "30")
        self.entry.pack(side="left", padx=5)

        # Presets
        preset_frame = ttk.Frame(self.root)
        preset_frame.pack(pady=10)
        ttk.Button(preset_frame, text="Pomodoro (25)", command=lambda: self.set_preset(25)).pack(side="left", padx=5)
        ttk.Button(preset_frame, text="Break (30)", command=lambda: self.set_preset(30)).pack(side="left", padx=5)
        ttk.Button(preset_frame, text="Focus (60)", command=lambda: self.set_preset(60)).pack(side="left", padx=5)

        # Buttons
        btn_frame = ttk.Frame(self.root)
        btn_frame.pack(pady=15)
        ttk.Button(btn_frame, text="Start", command=self.start_timer, bootstyle=SUCCESS).grid(row=0, column=0, padx=5)
        ttk.Button(btn_frame, text="Pause", command=self.pause_timer, bootstyle=WARNING).grid(row=0, column=1, padx=5)
        ttk.Button(btn_frame, text="Reset", command=self.reset_timer, bootstyle=DANGER).grid(row=0, column=2, padx=5)

    def set_preset(self, minutes):
        self.entry.delete(0, tk.END)
        self.entry.insert(0, str(minutes))

    def start_timer(self):
        if self.timer_id:
            self.root.after_cancel(self.timer_id)
        try:
            minutes = int(self.entry.get())
        except ValueError:
            minutes = 30
        self.current_minutes = minutes
        self.seconds_left = minutes * 60
        self.running = True
        self.update_timer()

    def update_timer(self):
        mins, secs = divmod(self.seconds_left, 60)
        self.timer_label.config(text=f"{mins:02d}:{secs:02d}")
        if self.running and self.seconds_left > 0:
            self.seconds_left -= 1
            self.timer_id = self.root.after(1000, self.update_timer)
        elif self.seconds_left == 0:
            self.on_timer_end()

    def pause_timer(self):
        self.running = False

    def reset_timer(self):
        self.running = False
        self.seconds_left = self.current_minutes * 60
        mins, secs = divmod(self.seconds_left, 60)
        self.timer_label.config(text=f"{mins:02d}:{secs:02d}")

    def play_alarm(self):
        while not self.stop_alarm_flag[0]:
            winsound.Beep(1000, 300)
            winsound.Beep(1200, 300)

    def stop_alarm(self):
        self.stop_alarm_flag[0] = True

    def on_timer_end(self):
        # Start alarm loop
        self.stop_alarm_flag[0] = False
        threading.Thread(target=self.play_alarm, daemon=True).start()

        popup = tk.Toplevel(self.root)
        popup.title("Break Time! 🥤")
        popup.geometry("300x180")
        popup.attributes("-topmost", True)

        ttk.Label(popup, text="Take a break! 💧", font=("Segoe UI", 14)).pack(pady=15)

        ttk.Button(popup, text="Snooze (5 min)", command=lambda: [self.stop_alarm(), self.snooze(), popup.destroy()],
                   bootstyle=INFO).pack(pady=5)
        ttk.Button(popup, text="Restart", command=lambda: [self.stop_alarm(), self.start_timer(), popup.destroy()],
                   bootstyle=SUCCESS).pack(pady=5)
        ttk.Button(popup, text="Close", command=lambda: [self.stop_alarm(), popup.destroy()],
                   bootstyle=SECONDARY).pack(pady=5)

    def snooze(self):
        self.seconds_left = 5 * 60
        self.running = True
        self.update_timer()


if __name__ == "__main__":
    app = tb.Window(themename="darkly")  # modern dark theme
    BreakTimerApp(app)
    app.mainloop()
