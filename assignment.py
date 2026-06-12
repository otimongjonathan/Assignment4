USERS = {"admin": {"password": "admin123", "role": "Admin"},"customer": {"password": "cust123", "role": "Customer"},"cashier": {"password": "cash123", "role": "Cashier"}}

VALID_COUPONS = {"SAVE10": 10.0,"WELCOME20": 20.0,"ADMIN15": 15.0}

CUSTOMER_COUPON = {"CUST5": 5.0}

TAX_RATES = {"Kampala": 18.0,"Jinja": 17.0,"Mbale": 16.0,"Soroti": 15.5,"Moroto": 14.0,"Arua": 16.5}

DEFAULT_TAX_RATE = 19.0

DISCOUNT_TIERS = [(300000, 900000, 5.0),(900001, 2000000, 6.0),(2000001, float('inf'), 7.0)]

def login():
    print("         E‑COMMERCE PLATFORM LOGIN")
    username = input("Enter your username: ").strip().lower()
    password = input("Enter your password: ").strip()

    if username in USERS and USERS[username]["password"] == password:
        role = USERS[username]["role"]
        print(f"\n          Login successful! Role: {role}\n")
        return username, role
    else:
        print("Invalid username or password. Exiting...")
        return None, None

def get_subtotal():
    while True:
        try:
            subtotal = float(input("Enter the subtotal (amount before tax & discount): UGX "))
            if subtotal < 0:
                print("Subtotal cannot be negative. Please try again.")
                continue
            return subtotal
        except ValueError:
            print("Invalid input. Please enter a numeric value.")

def get_location():
    location = input("Enter your location (Kampala, Jinja, Mbale, Soroti, Moroto, Arua): ").strip().capitalize()
    return location

def get_coupon_code(role):
    if role == "Cashier":
        print("Cashiers are not allowed to apply coupons.")
        return None
    code = input("Enter coupon code (or press Enter to skip): ").strip().upper()
    return code if code else None

def get_tax_rate(location):
    rate = TAX_RATES.get(location, DEFAULT_TAX_RATE)
    if location not in TAX_RATES:
        print(f"Location '{location}' not recognised. Using default tax rate {DEFAULT_TAX_RATE}%.")
    return rate

def get_tier_discount(subtotal):
    for low, high, percent in DISCOUNT_TIERS:
        if low <= subtotal <= high:
            return percent
    return 0.0

def apply_coupon(coupon_code, role):
    if not coupon_code:
        return 0.0

    if role == "Admin":
        if coupon_code in VALID_COUPONS:
            print(f"Admin coupon '{coupon_code}' applied: {VALID_COUPONS[coupon_code]}% extra discount.")
            return VALID_COUPONS[coupon_code]
        else:
            print(f"Invalid coupon code '{coupon_code}'. No extra discount.")
            return 0.0

    elif role == "Customer":
        if coupon_code in CUSTOMER_COUPON:
            print(f"Customer coupon '{coupon_code}' applied: {CUSTOMER_COUPON[coupon_code]}% extra discount.")
            return CUSTOMER_COUPON[coupon_code]
        else:
            print(f"Coupon '{coupon_code}' not allowed for Customers. No extra discount.")
            return 0.0
    else: 
        return 0.0


def calculate_final_amount(subtotal, tax_rate, tier_discount_pct, coupon_discount_pct):
    total_discount_pct = tier_discount_pct + coupon_discount_pct
    if total_discount_pct > 100.0:
        total_discount_pct = 100.0

    discount_amount = subtotal * (total_discount_pct / 100.0)
    after_discount = subtotal - discount_amount
    tax_amount = after_discount * (tax_rate / 100.0)
    final_total = after_discount + tax_amount

    return discount_amount, after_discount, tax_amount, final_total

def display_invoice(role, subtotal, location, tax_rate,tier_discount_pct, coupon_discount_pct,discount_amount, after_discount, tax_amount, final_total):
    total_discount_pct = tier_discount_pct + coupon_discount_pct
    print("\n" + ":" * 40)
    print("                 INVOICE")
    print(":" * 40)
    print(f"User role          : {role}")
    print(f"Subtotal           : UGX {subtotal:,.2f} ")
    print(f"Location           : {location.upper()}")
    print(f"Tax rate           : {tax_rate}%")
    print(f"Tier discount      : {tier_discount_pct}%")
    print(f"Coupon discount    : {coupon_discount_pct}%")
    print(f"Total discount     : {total_discount_pct}%")
    print(f"Discount amount    : UGX {discount_amount:,.2f}")
    print(f"After discount     : UGX {after_discount:,.2f}")
    print(f"Tax amount         : UGX {tax_amount:,.2f}")
    print(f"FINAL TOTAL        : UGX {final_total:,.2f}")
    print(":" * 40)

def main():
    username, role = login()
    if not username:
        return  
    subtotal = get_subtotal()
    location = get_location()
    coupon_code = get_coupon_code(role)

    tax_rate = get_tax_rate(location)

    tier_discount_pct = get_tier_discount(subtotal)
   
    coupon_discount_pct = apply_coupon(coupon_code, role)
  
    discount_amount, after_discount, tax_amount, final_total = calculate_final_amount(subtotal, tax_rate, tier_discount_pct, coupon_discount_pct)

    display_invoice(role, subtotal, location, tax_rate,tier_discount_pct, coupon_discount_pct,discount_amount, after_discount, tax_amount, final_total)

if __name__ == "__main__":
    main()