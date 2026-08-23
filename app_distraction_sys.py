import time
import psutil
from plyer import notification
import winsound  # For the beep on Windows

# Use process names with or without the .exe suffix.
app_list = {
    "chrome", "discord", "spotify", "whatsapp", "telegram",
    "slack", "messenger"
}

def app_key(process_name):
    return process_name.lower().removesuffix(".exe")

def get_detected_apps():
    detected = []
    for process in psutil.process_iter(['name', 'pid']):
        try:
            pname = process.info['name']
            pid = process.info['pid']
            if pname and app_key(pname) in app_list:
                detected.append((pname, pid))
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass
    return detected

def check_apps():
    detected = get_detected_apps()
    if detected:
        return detected[0]
    return None, None

def alert(app_name):
    notification.notify(
        title="Distraction Alert!",
        message=f"{app_name} is running. Time to focus!",
        timeout=5
    )
    # Play a beep sound
    winsound.Beep(1000, 500)  # Frequency: 1000 Hz, Duration: 500 ms

def kill(pid):
    try:
        target = psutil.Process(pid)
        target_name = app_key(target.name())
        matching_processes = [
            process for process in psutil.process_iter(['name', 'pid'])
            if process.info['name'] and app_key(process.info['name']) == target_name
        ]

        for process in matching_processes:
            try:
                process.terminate()
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass

        _, still_running = psutil.wait_procs(matching_processes, timeout=2)
        for process in still_running:
            try:
                process.kill()
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass

        print(f"{target.name()} processes have been terminated.")
    except Exception as e:
        print(f"Error terminating app: {e}")

def monitor():
    print("Distraction Monitor started...\n")
    while True:
        app_name, pid = check_apps()
        if app_name:
            print(f"{app_name} is distracting you!")
            alert(app_name)
            kill(pid)
        time.sleep(5)

if __name__ == "__main__":
    monitor()