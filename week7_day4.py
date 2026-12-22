import pandas as pd 
import numpy as np
data_df={
"tx_id": ["TX1", "TX2", "TX3", "TX4"],
"amount":[450, 12500, 3200, 8900],
"country": ["India", "Russia", "India", "USA"]

}
df=pd.DataFrame(data_df)
df["is_international"]=np.where(df["country"]=="India","No","Yes")

def func(amount):
    if amount>=10000:
        return "high risk"
    elif amount>=3000:
       return"medium risk"
    else:
        return"low risk"
df["risk_level"]= df["amount"].apply(func)
print(df)