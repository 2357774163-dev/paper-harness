import subprocess
r = subprocess.run(["python", "agent/outputs/plan_execute/step3_car.py"], capture_output=True, text=True)
print(r.stdout[-6000:])
print("STDERR:", r.stderr[-3000:])
