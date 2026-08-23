# Distraction Monitor

A Windows Python tool that watches for distracting applications, shows a desktop notification, plays a beep, and terminates all matching processes.

## Monitored apps

The default list includes:

- Chrome
- Discord
- Spotify
- WhatsApp
- Telegram
- Slack
- Messenger

## Requirements

- Windows
- Python 3.9 or newer
- `psutil`
- `plyer`

`time` and `winsound` are built into Python on Windows, so they do not need to be installed separately.

## Setup

Create or activate the project virtual environment, then install the dependencies:

```powershell
& ".\.venv\Scripts\python.exe" -m pip install -r requirements.txt
```

## Run

Start the monitor from the project folder:

```powershell
& ".\.venv\Scripts\python.exe" ".\app_distraction_sys.py"
```

Keep the terminal open while the monitor is running. It checks for configured apps every five seconds. When it finds one, it displays an alert and terminates all processes with that app name.

Press `Ctrl+C` in the terminal to stop the monitor.

## Add or remove apps

Edit `app_list` in `app_distraction_sys.py`. Use the process name without `.exe`:

```python
app_list = {
    "chrome", "discord", "whatsapp", "zoom"
}
```

To find an app's process name, open Windows Task Manager, go to the **Details** tab, and check the **Name** column.

## Important

This program force-terminates matching applications after a short graceful-termination attempt. Save your work before running it, especially when adding new process names.
