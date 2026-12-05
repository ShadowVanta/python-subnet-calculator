# Python Subnet Calculator

A command-line IPv4 subnet calculator developed using Python. This application calculates important subnet information from an IPv4 address and CIDR prefix, helping users understand and analyse IP addressing.

## Features

- **Network Address Calculation:** Identifies the network address of an IPv4 subnet.
- **Broadcast Address Calculation:** Determines the broadcast address.
- **Subnet Mask:** Displays the subnet mask corresponding to the CIDR prefix.
- **Wildcard Mask:** Calculates the inverse of the subnet mask.
- **CIDR Information:** Displays the network prefix and host bits.
- **Binary Subnet Mask:** Converts the subnet mask into binary representation.
- **Host Range Calculation:** Identifies the first and last usable host addresses.
- **Host Count:** Calculates total addresses and usable host addresses.
- **Default CIDR Handling:** Automatically assumes `/32` when no CIDR prefix is provided.
- **Input Validation:** Handles invalid IPv4 addresses and CIDR prefixes.
- **Interactive Interface:** Allows users to perform multiple subnet calculations without restarting the application.

## Technologies Used

- Python 3
- Python `ipaddress` module

## Requirements

- Python 3.8 or later
- Visual Studio Code or another Python-compatible editor (optional)

No external Python libraries are required.

## Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/ShadowVanta/python-subnet-calculator.git
```

### 2. Navigate to the project directory

```bash
cd python-subnet-calculator
```

### 3. Run the application

```bash
python main.py
```

### 4. Enter an IPv4 address

The application accepts IPv4 addresses with or without CIDR notation.

Examples:

```text
192.168.1.10/24
172.16.5.20/16
10.0.0.5/8
192.168.0.5
```

If no CIDR prefix is provided, the application automatically assumes `/32`.

## Example Output

For the input:

```text
192.168.1.10/24
```

The calculator produces:

| Property | Result |
|---|---|
| Network Address | 192.168.1.0 |
| Broadcast Address | 192.168.1.255 |
| Subnet Mask | 255.255.255.0 |
| Wildcard Mask | 0.0.0.255 |
| CIDR Prefix | /24 |
| Network Bits | 24 |
| Host Bits | 8 |
| First Usable Host | 192.168.1.1 |
| Last Usable Host | 192.168.1.254 |
| Total Addresses | 256 |
| Usable Host Count | 254 |

## Project Structure

```text
python-subnet-calculator/
│
├── main.py
├── README.md
└── .gitignore
```

## Learning Objectives

This project demonstrates practical application of:

- IPv4 addressing and subnetting.
- CIDR notation and subnet masks.
- Network and broadcast address calculations.
- Python functions and conditional statements.
- Exception handling and input validation.
- Python's built-in `ipaddress` module.

## Author

**ShadowVanta**

Computer Networks and Cybersecurity Student

GitHub: https://github.com/ShadowVanta

---

*Developed as part of my practical learning journey in networking, Python programming and cybersecurity.*