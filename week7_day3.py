import pandas as pd
transactions_df={
	"tx_id": ["T101", "T102", "T103", "T104"],
	"cust_id": [1, 2, 1, 99] ,
	"amount": [2500, 1800, 3200, 500]
    }
customers_df={
	"cust_id": [1, 2, 3],
	"city": ["Pune", "Mumbai", "Delhi"]
    }
transactions_df=pd.DataFrame(transactions_df)
customers_df=pd.DataFrame(customers_df)
merged_df=pd.merge(
    left=transactions_df,
    right=customers_df,
    on="cust_id",
    how="left"
)
merged_df["city"]=merged_df["city"].fillna("Guest_Location")
city_total=merged_df.groupby("city")["amount"].sum()
print(city_total)
