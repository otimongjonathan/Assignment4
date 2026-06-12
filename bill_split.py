def get_positive_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
            else:
                print("Please enter a positive number.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value >= 1:
                return value
            else:
                print("Please enter a number of people greater than 0.")
        except ValueError:
            print("Invalid input. Please enter an integer.")

def get_tip_percentage():
    print("\nTip options: 10%, 15%, 20%, or custom")
    choice = input("Enter 10, 15, 20, or 'custom': ").strip().lower()
    if choice == 'custom':
        return get_positive_float("Enter custom tip percentage (e.g., 18): ")
    elif choice in ['10', '15', '20']:
        return float(choice)
    else:
        print("Invalid choice. Defaulting to 15%.")
        return 15.0

def main():
    print("Bill Split Calculator (UGX) \n")
    bill = get_positive_float("Total bill amount (UGX): UGX ")
    people = get_positive_int("Number of people: ")
    tip_percent = get_tip_percentage()

    tip_amount = bill * (tip_percent / 100)
    total_bill = bill + tip_amount
    per_person = total_bill / people

 
    print("\n" + ":" * 20)
    print("RECEIPT (UGX)")
    print(":" * 20)
    print(f"Original bill:     UGX {bill:,.2f}")
    print(f"Tip percentage:    {tip_percent:.0f}%")
    print(f"Tip amount:        UGX {tip_amount:,.2f}")
    print(f"Total bill:        UGX {total_bill:,.2f}")
    print(f"Number of people:  {people}")
    print(f"Each person pays:  UGX {per_person:,.2f}")
    print(":" * 20)

if __name__ == "__main__":
    main()