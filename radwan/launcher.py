import subprocess
import sys
import time

print("=" * 60)
print("Flask Application Launcher")
print("=" * 60)
print()
print("Starting Flask application...")
print("The application will be available at: http://127.0.0.1:5000")
print()
print("Press Ctrl+C to stop the server")
print("-" * 60)
print()

try:
    proc = subprocess.Popen([
        sys.executable,
        'index.py'
    ])
    proc.wait()
except KeyboardInterrupt:
    print("\nShutting down Flask application...")
    proc.terminate()
    proc.wait()
    print("Application stopped.")
