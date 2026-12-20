import threading
import subprocess
import os
import uvicorn

URL = "http://127.0.0.1:8000"


def open_chrome():
    chrome_paths = [
        os.path.join(
            os.environ.get("PROGRAMFILES", ""),
            "Google/Chrome/Application/chrome.exe"
        ),
        os.path.join(
            os.environ.get("PROGRAMFILES(X86)", ""),
            "Google/Chrome/Application/chrome.exe"
        ),
        os.path.join(
            os.environ.get("LOCALAPPDATA", ""),
            "Google/Chrome/Application/chrome.exe"
        )
    ]

    for path in chrome_paths:
        if os.path.isfile(path):
            subprocess.Popen([path, URL])
            return

    print("Chrome not found. Opening your default browser.")
    import webbrowser
    webbrowser.open(URL)


if __name__ == "__main__":

    threading.Timer(3, open_chrome).start()

    uvicorn.run(
        "app.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )