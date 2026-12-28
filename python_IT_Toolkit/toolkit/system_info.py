import platform

def system_info():
        print("\n=== System Information ===")

        print("Operating System:" , platform.system())
        print("OS version:" , platform.version())
        print("Computer Name:" , platform.node())
        print("Processer:" , platform.processor())
        print("Achitecture:" , platform.machine())