import subprocess, sys
r = subprocess.run([sys.executable, "agent/outputs/plan_execute/step6_compare_placebo.py"],
                   capture_output=True, text=True)
print(r.stdout[-8000:])
print("STDERR:", r.stderr[-3000:])
