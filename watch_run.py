import subprocess, sys
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import time, os

class ReloadHandler(FileSystemEventHandler):
    def __init__(self, script):
        self.script = script
        self.process = None
        self.run_script()

    def run_script(self):
        if self.process:
            self.process.kill()
        print(f"🔁 Restarting {self.script} ...")
        self.process = subprocess.Popen([sys.executable, self.script])

    def on_modified(self, event):
        if event.src_path.endswith(".py"):
            self.run_script()

if __name__ == "__main__":
    script = "main.py"   # 👈 your PyQt entry file
    handler = ReloadHandler(script)
    observer = Observer()
    observer.schedule(handler, ".", recursive=True)
    observer.start()
    print("👀 Watching for changes... Press Ctrl+C to stop.")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()
