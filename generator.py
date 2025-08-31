import random as r

def generate_voucher():
    nums = [r.randint(0, 9999) for _ in range(0, 9999)]
    vouchers = [f"P{str(n).zfill(4)}" for n in nums]
    return vouchers

if __name__ == "__main__":
    for voucher in generate_voucher():
        print(voucher)