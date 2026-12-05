import ipaddress


def display_header():
    """Display the application header."""

    print("\n" + "=" * 55)
    print("             PYTHON SUBNET CALCULATOR")
    print("=" * 55)
    print("        IPv4 Addressing and Subnet Analysis")
    print("=" * 55)


def calculate_subnet():
    """Calculate and display IPv4 subnet information."""

    ip_input = input("\nEnter IP address with CIDR: ")

    if "/" not in ip_input:
        ip_input = ip_input + "/32"  # Default to /32 if no CIDR is provided.

    try:
        # Convert input into an IPv4 network object.
        network = ipaddress.ip_network(ip_input, strict=False)

        # Ensure the input is IPv4.
        if not isinstance(network, ipaddress.IPv4Network):
            print("\nError: Please enter an IPv4 address.")
            return

        # Extract subnet information.
        network_address = network.network_address
        broadcast_address = network.broadcast_address
        subnet_mask = network.netmask
        prefix_length = network.prefixlen
        total_addresses = network.num_addresses

        # Calculate additional subnet information.
        host_bits = 32 - prefix_length
        wildcard_mask = network.hostmask

        # Convert subnet mask into binary.
        binary_mask = ".".join(
            format(int(octet), "08b") for octet in str(subnet_mask).split(".")
        )

        # Calculate usable host addresses.
        if prefix_length <= 30:
            first_host = network.network_address + 1
            last_host = network.broadcast_address - 1
            usable_hosts = total_addresses - 2

        elif prefix_length == 31:
            first_host = network.network_address
            last_host = network.broadcast_address
            usable_hosts = 2

        else:
            first_host = network.network_address
            last_host = network.network_address
            usable_hosts = 1

        # Display calculated subnet information.
        print("\n" + "-" * 55)
        print("                  SUBNET REPORT")
        print("-" * 55)

        print(f"{'IP Address:':<25} {ip_input}")
        print(f"{'Network Address:':<25} {network_address}")
        print(f"{'Broadcast Address:':<25} {broadcast_address}")
        print(f"{'Subnet Mask:':<25} {subnet_mask}")
        print(f"{'Wildcard Mask:':<25} {wildcard_mask}")
        print(f"{'CIDR Prefix:':<25} /{prefix_length}")
        print(f"{'Network Bits:':<25} {prefix_length}")
        print(f"{'Host Bits:':<25} {host_bits}")
        print(f"{'First Usable Host:':<25} {first_host}")
        print(f"{'Last Usable Host:':<25} {last_host}")
        print(f"{'Total Addresses:':<25} {total_addresses}")
        print(f"{'Usable Host Count:':<25} {usable_hosts}")

        print("-" * 55)
        print("Binary Subnet Mask:")
        print(binary_mask)
        print("-" * 55)

    except ValueError:
        print("\nInvalid input!")
        print("Please enter a valid IPv4 address with CIDR notation.")
        print("Example: 192.168.1.10/24")


def main():
    """Main application loop."""

    while True:
        display_header()

        calculate_subnet()

        # Ask whether the user wants another calculation.
        choice = (
            input("\nWould you like to calculate another subnet? (y/n): ")
            .strip()
            .lower()
        )

        if choice != "y":
            print("\nThank you for using Python Subnet Calculator!")
            print("Exiting application...")
            break


# Run the application.
if __name__ == "__main__":
    main()
