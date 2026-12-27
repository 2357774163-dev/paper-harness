import subprocess, sys
r = subprocess.run([sys.executable,"agent/outputs/plan_execute/step4_controls.py"],capture_output=True,text=True)
print(r.stdout[-7000:]); print("ERR:", r.stderr[-3000:])
