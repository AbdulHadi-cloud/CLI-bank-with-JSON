import json
import accounts
import transactions
from pathlib import Path
print ("""                                    ▄▄▄▀▀▀█                                                                  
                                     █   █                                                                   
  ▀▄▄▄  █▄▀   ▄▄▄▀     ▄▀▀█▀▀█▀▄▄    █ ░ █    ▀▄▄▄▀▀▀▄▄▄▄▄    ▀▄▄▄▄▄▄▄▀     ▀▄▄▄▄▄▄▄▀▄▄▄▄▄▄▀     ▄▀▀█▀▀█▀▄▄  
 ██▓██  █▓██  ██▓██   █ ░▒█  ▒█▓█░   █░▒░█   ██▓██    █▀▓▀▌  ██▓██▀██▓██   ██▓██▀██▓██▒███▓██   █ ░▒█  ▒█▓█░ 
█▓▒▓     ▓▒▓█   ▓▒▓█ █▒░▒░   ░▓▀▀▀   █▒▓▒█  █▓▒▓       ▀▀▀  █▓▒▓     ▓▒▓█ █▓▒▓ ▌ ▐ ▓▒▓█▌▐ ▓▒▓█ █▒░▒░   ░▓▀▀▀ 
█▒░▒▓   ▓▒░▒█  ▓▒░▒█ █▒▓▒█▀■▀▀▀      █▓█▓░  █▒░▒▓           █▒░▒▓   ▓▒░▒█ █▒░▒▓   ▓▒░▒█  ▓▒░▒█ █▒▓▒█▀■▀▀▀    
█░ ░▓   ▓░ ░█  ▓░ ░█ █▓█▓░    ▄▄■▄   █ ░ ▒  █░ ░▓    █░██▄  █░ ░▓   ▓░ ░█ █░ ░▓   ▓░ ░█  ▓░ ░█ █▓█▓░    ▄▄■▄ 
 █ ░▒▄ ▄▒░ ██▄▄▒░ █   █ ░▒▄ ▄▒░░▒▓▌  █░▒░▓   █ ░▒ ▄▄░░▒░▓■   █ ░▒ ▄ ▒░ █  ██ ░░   ░░ ██  ░░ ██  █ ░▒▄ ▄▒░░▒▓▌
  ▀▄▄▄▄▄▄▄▀ ▀▄▄▄▄▀      ▀▄▄▄▄▀▀▀▀    █▀▀▀      ▀▀▀■▀▀▀▀▀      ▀▄▄▄■▄▄▄▀   ▄▄▀▄▄   ▄▄▀▄▄  ▄▄▀▄▄    ▀▄▄▄▄▀▀▀▀  
                                    ▀▀                                                                       """)


acc=accounts.Account()
math=transactions.Math()



data_path = Path("data.json")
if data_path.exists() and data_path.stat().st_size > 0:
    with open("data.json", "r") as data_file:
        data = json.load(data_file)
else:
    data = {}

x=True
y=False

name = ""
pin = ""

while x:

    initial_input =input("Do you want to create an account? or Login ?")

    if initial_input =="login" or initial_input =="login " or initial_input =="Login":
        name=input("Enter your  name: ")
        pin = input("Enter your pin: ")
        if name in data and data[name]["pin"]== pin :
            print ("")
            print (f"welcome {name}.")
            print(f"Your account balance is {data[name]['balance']}.")
            with open ("data.json", "r") as data_file:
                data = json.load(data_file)
            x = False
            y = True

        else:
            print ("Account not registered or wrong information entered.Please make an account")
            continue

    elif initial_input =="create":
        name=input("Enter your name: ")
        pin = input("Enter your pin: ")
        if name in data :
            print (f"an account under this name already exists. please login")
            continue
        else  :
            acc.create_account(name,pin)
            print ("Your account has been created successfully , please login")
            with open ("data.json", "r") as data_file:
                data = json.load(data_file)
            continue



while y == True :
    with open("data.json", "r") as data_file:
        data = json.load(data_file)
    commands = input("Do you want to transfer , deposit , withdraw ,or quit ? ")

    if commands =="deposit" or commands =="deposit " :
        with open ("data.json", "r") as data_file:
            data = json.load(data_file)
        amount = float(input("Enter amount to deposit: "))
        math.deposit(name,amount)
        print ("Your account has been deposited successfully")
        continue

    if commands == "withdraw" or commands == "withdraw ":

        amount = float(input("Enter amount to withdraw: "))
        if amount > data[name]["balance"]:
            print (f"you dont have enough money , your current balance is {data[name]['balance']}")
        else:
            math.withdraw(name, amount)
            with open("data.json", "r") as data_file:
                data = json.load(data_file)
            print(f"money withdraw successfully remaining balance is {data[name]['balance']}")
        continue

    if commands == "transfer" or commands == "transfer " :
        with open ("data.json", "r") as data_file:
            data = json.load(data_file)
        recipient_name = input("Enter your recipient name: ")
        if recipient_name not in data:
            print(f"an account with the name {recipient_name} does not exist")
        else:
            amount = float(input("Enter amount to transfer: "))

            if data[name]["balance"] < amount or data[name]["balance"] == 0:
                print("You don't have enough money")

            else:
                math.transfer(name,recipient_name,amount)

    if commands == "quit " or commands == "quit":
        break


