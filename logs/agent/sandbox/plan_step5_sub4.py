import subprocess, sys
r = subprocess.run([sys.executable, "agent/outputs/plan_execute/step5_main_reg.py"], capture_output=True, text=True)
print(r.stdout[-6000:])
print("STDERR:", r.stderr[-2000:])
