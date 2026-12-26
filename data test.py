









import json

with open ('data.json' , 'r') as data_file:
    data = json.load(data_file)

data["user4"] = {
            "name": "blake",
            "pin": "987",
            "balance": 7.25
        }


with open ("data.json" ,"w"  ) as data_file:

    json.dump(data, data_file , indent = 4)





balance =(data ["user3"] ["balance"])










