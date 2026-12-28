from toolkit.system_info import system_info
from toolkit.network_info import network_info
from toolkit.connection_test import test_connection
from toolkit.disk_info import disk_info

def main():
    while True :
        print("\n=== IT DIAGNOSTIC TOOLKIT ===")
        print(" 1. System Information")
        print(" 2. Network Informtion")
        print(" 3. Testing Connection")
        print(" 4. Disk Information")
        print(" 5. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            system_info()

        elif choice == "2":
            network_info()

        elif choice == "3":
            test_connection()

        elif choice == "4":
            disk_info()

        elif choice == "5":
            break
        else:
            print("Invalid option. Please select a valid option.")

if __name__ == "__main__":
    main()