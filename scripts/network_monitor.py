# Project: Linux Network Performance & Attack Impact Analyzer
# Author: Lakshita sharma &&  Mukesh kumar
# Description: Monitors network performance and analyzes attack impact
import subprocess
import datetime

def run_command(command):
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    return result.stdout

timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
file_name = f"results/network_report_{timestamp}.txt"

with open(file_name, "w") as file:
    file.write("LINUX NETWORK PERFORMANCE REPORT\n")
    file.write("="*40 + "\n\n")

    file.write("PING TEST\n")
    file.write(run_command("ping -c 5 google.com"))

    file.write("\nTCP STATS\n")
    file.write(run_command("ss -s"))

print("Network report generated:", file_name)
