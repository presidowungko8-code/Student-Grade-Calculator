

class BankAccount:

    def __init__(self, acc_name, acc_type, acc_number, acc_password, acc_balance):
        self.acc_name = acc_name
        self.acc_type = acc_type
        self.acc_number = acc_number
        self.acc_password = acc_password
        self.acc_balance = acc_balance


    def greet_acc_owner(self):
        return f'Hello {self.acc_name}'

    def withdrawal(self):
        print('what do you wanna withdraw?')
        print('1. Money')
        print('2.Check')
        withdrawal_choice = input()
        if withdrawal_choice.isdigit:
            withdrawal_choice = int(withdrawal_choice)
            if withdrawal_choice == 1:
                self._money_withdraw()
            elif withdrawal_choice == 2:
                self._check_withdrawal()
            else:
                print("\nInvalid Choice")
        else:
            print('Invalid Input')

    def _money_withdraw(self):
        try:
            amount = float(input('How much do you wanna withdraw? '))
        except Exception as e: 
            print(f'ERROR: {e}')

        if amount.isinstance(float):
            if self.acc_balance < amount:
                print("Insufficient Funds! Try again or you're a rogue!!")
            elif amount <= 0:
                print("You can't withdraw 0.00 or less, who ly guy?")
            else:
                self.acc_balance -= amount
                print(f"You have withdrawn {amount} from your account. New balance is {self.acc_balance}")

            
        
            