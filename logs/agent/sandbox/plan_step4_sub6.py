import subprocess
print(subprocess.run(["python","agent/outputs/plan_execute/step4_controls.py"],capture_output=True,text=True).stdout[-6000:])
