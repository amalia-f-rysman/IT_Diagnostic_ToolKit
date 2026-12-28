import socket
import subprocess

def test_connection():
    while True:
        print("\n=== Connection Test ===")
        print("1. Ping Test")
        print("2. DNS Test")
        print("3. Back to Main Menu")
        choice = input("Select an option: ")

        if choice == "1":
            ping_test()
        elif choice == "2":
            dns_test()
        elif choice == "3":
            break
        else:
            print("Invalid option. Please select a valid option.")

def dns_test():
    domain = input("\nEnter a domain name: ").strip()

    if not domain:
        print("Invalid input. Please enter a valid domain name.")
        return

    try:
        ip_address = socket.gethostbyname(domain)
        print("\n=== DNS Test Result ===")
        print("Status: Success")
        print(f"Domain: {domain}")
        print(f"IP Address: {ip_address}")
    except socket.gaierror:
        print(f"\n=== DNS Test Result ===")
        print("Status: Failed - Unable to resolve domain name.")

def ping_test():

    destination = input("\nEnter an IP address or website: ").strip()

    if not destination:
        print("Invalid input. Please enter a valid IP address or website.")
        return
    try:
        result = subprocess.run(["ping", "-n", "4", destination], capture_output=True, text=True, timeout = 15)

        print("\n=== Ping Test Result ===")
        print(result.stdout)

        if result.returncode == 0:
            print("Network connectivity test successful!")
        else:
            print("Network connectivity test failed!")
    except subprocess.TimeoutExpired:
        print("Ping test timed out. Please check your network connection and try again.")
    except FileNotFoundError:
        print("Ping command not found. Please ensure that the ping utility is available on your system.")
