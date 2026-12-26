import json
from pathlib import Path


data_path = Path("data.json")
if data_path.exists() and data_path.stat().st_size > 0:
    with open("data.json", "r") as data_file:
        data = json.load(data_file)
else:
    data = {}

class Math :

    def __init__(self):
        self.balance = 0


    def deposit(self,account_name, amount):
        with open ("data.json", "r") as f:
            data = json.load(f)
        data[account_name]["balance"] += amount

        with open('data.json', "w") as f:
            json.dump(data , f , indent=4)

    def withdraw(self,account_name , amount):
        with open ("data.json", "r") as f:
            data = json.load(f)
        if data[account_name]["balance"] >= amount:
            data[account_name]["balance"] -= amount

            with open('data.json', "w") as f:
                json.dump(data , f , indent=4)



    def transfer(self,sender ,receiver, amount):


            data[sender]["balance"] -= amount
            with open('data.json', "w") as f:
                json.dump(data , f , indent=4)
            data[receiver]["balance"] += amount
            with open('data.json', "w") as f:
                json.dump(data , f , indent=4)
            print("Transfer successful")


