
from shutil import disk_usage

def main():

    total, used, _ = disk_usage("/")

    used_percent = used / total * 100

    warning_threshold = 80

    print("System Health Monitor")

    print(f"Disk usage (/): {used_percent:.1f}%")

    if used_percent >= warning_threshold:

        print(f"WARNING: Disk usage reached {warning_threshold}%.")

    else:

        print(f"OK: Disk usage is below {warning_threshold}%.")

if __name__ == "__main__":

    main()

