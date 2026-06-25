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
        
        
    
        
jonahs_account = Withdraw_Cash('2319902212',0,14000000)
jonahs_account.transaction_details(1200000)
jonahs_account.print_withdraw_details


mercys_account = Deposit('2274533222',0,10000000)
mercys_account.transaction_details(1200000)
mercys_account.print_deposit_details


transfer_account = Transfer_Funds('9911002233',0,5000000)
transfer_account.transaction_details(1500000,'4455667788')
transfer_account.print_transfer_details