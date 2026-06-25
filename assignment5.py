#Banking System Overriding and Overloading
class Transaction:
    def __init__(self,account_number,transaction_amount,account_balance):
        self.__account_number = account_number
        self.transaction_amount = transaction_amount
        self._account_balance = account_balance

    def _get_account_number(self):
        return self.__account_number
        
    def _get_account_balance(self):
        return self._account_balance
    
    def _set_account_balance(self,account_balance):
        self._account_balance = account_balance
        
    def transaction_details(self):
        print('::::::::::TRANSACTION DETAILS::::::')
        print(f'ACCOUNT NUMBER: {self.__account_number}')
        print(f'TRANSACTION AMOUNT: {self.transaction_amount}')
        print(f'ACCOUNT BALANCE: {self._account_balance}')
    
    
class Withdraw_Cash(Transaction):
    def transaction_details(self,withdraw_amount):
        if withdraw_amount < self._get_account_balance() and withdraw_amount > 5000:
            new_balance = self._get_account_balance() - withdraw_amount
            self._set_account_balance(new_balance)
            self.withdraw_amount = withdraw_amount
            self.new_balance = new_balance
            print(f'You have withdrawn UGX. {withdraw_amount} only. Current balance is UGX. {new_balance}. ')
            
        else:
            print(f'Withdrawal of UGX. {withdraw_amount} has been declined.Check your account and confirm the amount is more than your account balance.')
    
    @property    
    def print_withdraw_details(self):
        print(':::::::::TRANSACTION DETAILS::::::::')
        print(f'ACCOUNT NUMBER : {self._get_account_number()}')
        print(f'WITHDRAW AMOUNT: UGX. {self.withdraw_amount}')
        print(f'ACCOUNT BALANCE: UGX. {self.new_balance}')
        
        
class Deposit(Transaction):
    def transaction_details(self,deposit_amount):
        if deposit_amount > 0:
            new_balance = deposit_amount + self._get_account_balance()
            self._set_account_balance(new_balance)
            self.new_balance = new_balance
            self.deposit_amount = deposit_amount
            print(f'Deposit of UGX. {deposit_amount}. Current balance is UGX. {new_balance}')
            
        else:
            print(f'Deposit of UGX. {deposit_amount} has failed.')
    
    @property  
    def print_deposit_details(self):
        print(':::::::::TRANSACTION DETAILS::::::::')
        print(f'ACCOUNT NUMBER : {self._get_account_number()}')
        print(f'DEPOSIT AMOUNT : UGX. {self.deposit_amount}')
        print(f'ACCOUNT BALANCE: UGX. {self.new_balance}')


class Transfer_Funds(Transaction):
    def transaction_details(self,transfer_amount,recipient_account_number):
        if transfer_amount > 0 and transfer_amount < self._get_account_balance():
            new_balance = self._get_account_balance() - transfer_amount
            self._set_account_balance(new_balance)
            self.transfer_amount = transfer_amount
            self.recipient_account_number = recipient_account_number
            self.new_balance = new_balance
            print(f'Transfer of UGX. {transfer_amount} to account {recipient_account_number} was successful. Current balance is UGX. {new_balance}')
        else:
            print(f'Transfer of UGX. {transfer_amount} has failed.')
            
    @property
    def print_transfer_details(self):
        print(':::::::::TRANSACTION DETAILS::::::::')
        print(f'ACCOUNT NUMBER : {self._get_account_number()}')
        print(f'TRANSFER AMOUNT: UGX. {self.transfer_amount}')
        print(f'RECIPIENT ACCOUNT: {self.recipient_account_number}')
        print(f'ACCOUNT BALANCE: UGX. {self.new_balance}')


def ask_exit_or_continue():
    """Ask the user after each transaction what to do next."""
    while True:
        print("\n" + "-" * 35)
        print("What would you like to do next?")
        print("1. Go back to Main Menu")
        print("2. Exit the program")
        choice = input("Enter your choice (1 or 2): ").strip()
        
        if choice == "1":
            return True   # Continue to main menu
        elif choice == "2":
            print("\n✅ Thank you for banking with us. Goodbye!")
            return False  # Exit program
        else:
            print("❌ Invalid choice. Please enter 1 or 2.")


def main():
    print("=== WELCOME TO THE BANKING SYSTEM ===")
    
    # Get account details
    account_number = input("Enter your account number: ")
    
    while True:
        try:
            account_balance = float(input("Enter your current account balance: UGX "))
            if account_balance >= 0:
                break
            print("Balance cannot be negative.")
        except ValueError:
            print("Invalid input. Please enter a number.")

    # --- Main menu loop ---
    while True:
        print("\n" + "=" * 35)
        print("SELECT TRANSACTION TYPE:")
        print("1. Withdraw Cash")
        print("2. Deposit Cash")
        print("3. Transfer Funds")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ").strip()

        # ---- OPTION 1: WITHDRAW ----
        if choice == "1":
            try:
                amount = float(input("Enter amount to withdraw: UGX "))
                transaction = Withdraw_Cash(account_number, amount, account_balance)
                transaction.transaction_details(amount)
                account_balance = transaction._get_account_balance()
                transaction.print_withdraw_details
            except ValueError:
                print("❌ Invalid amount. Please enter numbers only.")
            
            # Ask what to do next
            if not ask_exit_or_continue():
                return  # Exit the program

        # ---- OPTION 2: DEPOSIT ----
        elif choice == "2":
            try:
                amount = float(input("Enter amount to deposit: UGX "))
                transaction = Deposit(account_number, amount, account_balance)
                transaction.transaction_details(amount)
                account_balance = transaction._get_account_balance()
                transaction.print_deposit_details
            except ValueError:
                print("❌ Invalid amount. Please enter numbers only.")
            
            if not ask_exit_or_continue():
                return

        # ---- OPTION 3: TRANSFER ----
        elif choice == "3":
            try:
                amount = float(input("Enter amount to transfer: UGX "))
                recipient = input("Enter recipient account number: ")
                transaction = Transfer_Funds(account_number, amount, account_balance)
                transaction.transaction_details(amount, recipient)
                account_balance = transaction._get_account_balance()
                transaction.print_transfer_details
            except ValueError:
                print("❌ Invalid amount. Please enter numbers only.")
            
            if not ask_exit_or_continue():
                return

        # ---- OPTION 4: EXIT ----
        elif choice == "4":
            print("\n✅ Thank you for banking with us. Goodbye!")
            break

        # ---- INVALID OPTION ----
        else:
            print("❌ Invalid choice. Please select 1, 2, 3, or 4.")
            # Invalid menu choice: ask if they want to try again or exit
            if not ask_exit_or_continue():
                return

# Run the program
if __name__ == "__main__":
    main()
        
'''jonahs_account = Withdraw_Cash('2319902212',0,14000000)
jonahs_account.transaction_details(1200000)
jonahs_account.print_withdraw_details


mercys_account = Deposit('2274533222',0,10000000)
mercys_account.transaction_details(1200000)
mercys_account.print_deposit_details


transfer_account = Transfer_Funds('9911002233',0,5000000)
transfer_account.transaction_details(1500000,'4455667788')
transfer_account.print_transfer_details'''