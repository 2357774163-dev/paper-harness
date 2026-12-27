import subprocess, sys
r = subprocess.run([sys.executable, "agent/outputs/plan_execute/reproduce.py"],
                   capture_output=True, text=True, cwd=".")
print(r.stdout[-6000:])
print("STDERR:", r.stderr[-3000:])
print("rc:", r.returncode)
