import logging as lg
lg.basicConfig(filename="app.log",
               level= lg.DEBUG,
               format = "[%(asctime)s - %(levelname)s] - %(message)s")
# operations 
operations = (
    "1. Balance enquiry\n",
    "2. withdrawal\n",
    "3. Deposite\n",
    "4. Transfer\n",
    "5. History\n",
    "6. Exit\n"
)

# accounts table
account_details = {70481: 2002,
                   123456: 4321}


# users_table
users_table = {70481:['Mohan','10-10-2002',1000],
               123456:["raju",'01-01-2000',1500]
               }


# transaction table
transaction_table ={
    70481:[],
    123456:[]
}
# checking user login
def check_login(account_no:int, pin:int):
    #check user present in accounts table
    if account_no in account_details:
        # pin validation
        if account_details[account_no] == pin:
            lg.info("user successfully logined")
            return True
        else:
            lg.warning("Incorrect login credentials")
    else:
        lg.warning("user not found")
        return False
# balance enquiry function    
def balance_enuiry(account_no):
    lg.debug("user in balance page")
    if account_no in  users_table:
        amount = users_table[account_no][2]
        lg.info(f'{account_no} user current amount {amount}')
        print(f'{account_no} user current amount {amount}')
    else:
        lg.warning("User not fount")
        print("User not found")
    
# withdrawal function
def withdrawal(account_no):
    lg.debug("user in withdrawal page")
    amount = users_table[account_no][2]
    withdraw_amount = int(input("Please enter withdraw amount: "))
    if amount >= withdraw_amount:
        users_table[account_no][2] -= withdraw_amount
        lg.info(f"{withdraw_amount} withdraw successfully and current amount {users_table[account_no][2]}")
        print(f"{withdraw_amount} withdraw successfully and current amount {users_table[account_no][2]}")
    else:
        lg.warning("insufficent balance")
        print("insufficent balance")

# deposite function
def deposite(account_no):
    lg.debug("user in deposite page")
    deposite_amount = int(input("Please enter deposite amount: "))
    
    users_table[account_no][2] += deposite_amount
    lg.info(f"{deposite_amount} deposited successfully and current amount {users_table[account_no][2]}")
    print(f"{deposite_amount} deposited successfully and current amount {users_table[account_no][2]}")
    

# transfer function
def transfer(account_no):
    lg.debug("user in transfer page")
    transfer_account = int(input("Enter transfer account number: ")) 
    amount = users_table[account_no][2]
    transfer_amount = int(input("Please enter transfer amount: "))
    lg.info(f'Receiver account is {transfer_account} and amount transfersd is {transfer_amount}')
    if transfer_account in users_table:
        if amount >= transfer_amount:
            # amount updated in accounts
            users_table[account_no][2] -= transfer_amount
            users_table[transfer_account][2] += transfer_amount
            
            lg.info(f"{transfer_amount} transfer successfully and current balance is {users_table[account_no][2]}")
            print(f"{transfer_amount} transfer successfully and current balance is {users_table[account_no][2]}")
        else:
            lg.warning("insufficent amount")
            print("insufficent amount")
    else:
        lg.warning(f'{transfer_account} user not found')
        print(f'{transfer_account} user not found')
    

# history function
def history(account_no):
    lg.debug("user in history page")
    print("Function developing under processing")
    
    pass

# exit function
def exit_fun():
    lg.debug("user in exit page")
    print("successfully exited form Codegnan Online Bank")
    return True
    
   

# select  operation
def chose_operation(account_no:int, choice:int):
    val = False
    if choice == 1:
        balance_enuiry(account_no=account_no)
    elif choice == 2:
        withdrawal(account_no=account_no)
    elif choice == 3:
        deposite(account_no=account_no)
    elif choice == 4:
        transfer(account_no=account_no)
    elif choice == 5:
        history(account_no=account_no)
    elif choice == 6:
        val = exit_fun()
    else:
        print("Invalid choice, please select between 1-6")
    if val:
        return val

# main function
if __name__ == "__main__":
    print("Welcome to the online Codegnan Banking")
    lg.info("Welcome to the online Codegnan Banking")
    account_no = int(input("Please, enter your account number: "))
    pin = int(input("Please, enter your pin: "))
    lg.info(f"user account number is {account_no} and pin is {pin}")
    while True:
        if check_login(account_no=account_no, pin=pin):
            print(*operations)
            lg.info(operations)
            choice = int(input("Select operation(1-6):"))
            exit_fun_val = chose_operation(account_no = account_no, choice=choice)
            if exit_fun_val:
                break
            
    
        else:
            lg.warning(f"login credentials incorrect {account_no} and {pin}")
            print(f"login credentials incorrect {account_no} and {pin}")