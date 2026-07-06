import os
import sys
import subprocess
import webbrowser
import time

def install_dependencies():
    """Installs dependencies from requirements.txt if missing."""
    print("[SYS] Initializing core modules. Checking dependencies...")
    try:
        import fastapi
        import uvicorn
        import psutil
        from google import genai
        import websockets
        import PIL
        import win32com.client
        print("[SYS] All critical modules verified.")
    except ImportError:
        print("[SYS] Core dependencies missing. Initiating installation sequence...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
            print("[SYS] Core modules compiled and operational.")
        except Exception as e:
            print(f"[ERROR] Failed to install dependency pool: {e}")
            sys.exit(1)

def main():
    # 1. Install packages if not present
    install_dependencies()

    # 2. Add watch folder default content so the user can test file watchdog operations
    watch_folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "watch_folder")
    os.makedirs(watch_folder, exist_ok=True)
    
    test_file = os.path.join(watch_folder, "readme.txt")
    if not os.path.exists(test_file):
        with open(test_file, "w") as f:
            f.write("Welcome, sir. Place any file here for J.A.R.V.I.S. hot-folder processing.")

    # 3. Boot FastAPI Server in background
    print("[SYS] Booting J.A.R.V.I.S. API server in background on port 8000...")
    try:
        def start_web_server():
            import uvicorn
            from app.main import app as fastapi_app
            uvicorn.run(fastapi_app, host="127.0.0.1", port=8000, log_level="warning")

        import threading
        threading.Thread(target=start_web_server, daemon=True).start()
    except Exception as e:
        print(f"[WARN] Failed to start backend web server: {e}")

    # Start backup watchdog sync to pendrive
    try:
        from app.backup_watchdog import start_backup_sync
        start_backup_sync()
    except Exception as e:
        print(f"[WARN] Failed to start backup watchdog sync: {e}")

    # 4. Launch native Desktop GUI
    print("[SYS] Activating J.A.R.V.I.S. Desktop HUD interface...")
    try:
        import tkinter as tk
        from app.desktop_ui import JarvisDesktopApp
        root = tk.Tk()
        app = JarvisDesktopApp(root)
        root.mainloop()
    except KeyboardInterrupt:
        print("\n[SYS] Core shutdown sequence complete. Goodbye, sir.")

if __name__ == "__main__":
    main()
