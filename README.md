# Break Timer ⏰

A modern, minimal desktop timer app for Windows 11 that reminds you to take breaks, drink water, or focus with Pomodoro sessions.  
Built with **Python** and **Tkinter + ttkbootstrap**.

![screenshot](assets/break-timer.png)

---

## ✨ Features

- 🎯 Always on top (Picture-in-Picture effect)
- ⏱ Default 30-minute timer with custom input
- ⚡ Presets: Pomodoro (25), Break (30), Focus (60)
- ⏯ Start, Pause, Resume, Reset
- 🔔 Alarm sound until dismissed
- 😴 Snooze (5 min), Restart, or Close when timer ends
- 🌗 Modern UI with dark theme (thanks to `ttkbootstrap`)

---

## 🚀 Installation

1. **Clone the repo**

   ```bash
   git clone https://github.com/MelloAngelos/break-timer.git
   cd break-timer
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Run the app**

   ```bash
   python src/break-timer.py
   ```

---

## 🛠 Build Executable (Optional)

If you want a standalone `.exe`:

```bash
pip install pyinstaller
pyinstaller --onefile --noconsole src/break-timer.py
```
