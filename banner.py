import pyfiglet as pf

def print_banner():
    banner = pf.figlet_format("HOLA!", font="slant")

    lines = ["Microtik Auto Voucher", "by ramisys"]
    pad_x = 3
    pad_y = 1

    width = max(len(line) for line in lines) + (pad_x * 2)

    print(banner)

    print("+" + "-" * (width + 2) + "+")

    # Top padding
    for _ in range(pad_y):
        print("| " + " " * width + " |")

    # Text lines with padding
    for line in lines:
        print("| " + line.center(width) + " |")

    # Bottom padding
    for _ in range(pad_y):
        print("| " + " " * width + " |")

    print("+" + "-" * (width + 2) + "+")