import os
import subprocess

commands = ["whoami", "ipconfig"]

if not os.path.exists("output"):
    os.mkdir("output")

def connect_and_run(ip):
    print(f"Running commands locally on {ip}...")
    
    output = ""
    
    for cmd in commands:
        result = subprocess.getoutput(cmd)
        output += f"\n\n### {cmd} ###\n{result}"
    
    with open(f"output/{ip}.txt", "w") as file:
        file.write(output)
    
    print("Saved output")

devices = ["127.0.0.1"]

for device in devices:
    connect_and_run(device)