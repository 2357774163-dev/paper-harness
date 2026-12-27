import subprocess, sys
r = subprocess.run([sys.executable, "agent/outputs/react/reproduce.py"], capture_output=True, text=True)
print(r.stdout[-6000:])
print("STDERR:", r.stderr[-3000:])
