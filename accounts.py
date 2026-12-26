import json
from pathlib import Path
class Account:


    def __init__(self ):
        self.account_name = 0
        self.account_balance = 0
        self.account_pin = 0


    def create_account(self,account_name, account_pin  ):

        self.account_name = account_name
        self.account_pin = account_pin
        self.account_balance = 0

        data_path = Path("data.json")
        if data_path.exists() and data_path.stat().st_size > 0:
            with open ("data.json" , "r" ) as data_file:
                data = json.load(data_file)

        else :
            data = {}

        data [account_name] = {"name":self.account_name,"pin":self.account_pin ,"balance":self.account_balance}


        with open ('data.json', 'w') as json_file:
            json.dump(data,json_file ,indent=4)
