import psutil

def disk_info():
    print("\n=== Disk Information ===")

    disk = psutil.disk_usage("C://")

    total_space = disk.total / (1024 ** 3)
    used_space = disk.used / (1024 ** 3)
    free_space = disk.free / (1024 ** 3)

    print("Total Space:" , f"{total_space:.2f} GB")
    print("Used Space:" , f"{used_space:.2f} GB")
    print("Free Space:" , f"{free_space:.2f} GB")
    print("Disk Usage:" , f"{disk.percent:.2f}%")

    if disk.percent >= 90:
        print("Warning: Disk usage is above 90%. Consider freeing up space.")
    elif disk.percent >= 75:
        print("Warning: Disk usage is above 75%. Monitor disk space usage.")
    else:
        print("Disk usage is within normal limits.")