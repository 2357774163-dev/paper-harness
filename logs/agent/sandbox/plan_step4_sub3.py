import subprocess
print(subprocess.run(["python","code/step4_verify_main_reg.py"],capture_output=True,text=True).stdout)