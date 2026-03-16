#!/usr/bin/env python3
"""Show system uptime and load averages."""
import os, time, subprocess, platform
def main():
    if platform.system() == "Darwin":
        out = subprocess.run(["sysctl", "-n", "kern.boottime"], capture_output=True, text=True).stdout
        import re; m = re.search(r'sec = (\d+)', out)
        if m:
            boot = int(m.group(1)); up = time.time() - boot
            days, rem = divmod(int(up), 86400); hours, rem = divmod(rem, 3600); mins = rem // 60
            print(f"Uptime: {days}d {hours}h {mins}m")
    load = os.getloadavg()
    print(f"Load: {load[0]:.2f} {load[1]:.2f} {load[2]:.2f} (1/5/15 min)")
if __name__ == "__main__": main()
