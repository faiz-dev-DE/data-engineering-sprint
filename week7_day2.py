import pandas as pd
data={
"order_id": ["ORD1", "ORD2", "ORD1", "ORD3"],
"order_date": ["2026-11-01", "11/05/2026", "2026-11-01", "Nov 10, 2026"],
"amount": [500, 1200, 500, 800]
}
df=pd.DataFrame(data)
df = df.drop_duplicates(subset=["order_id"], keep="first")
df["order_date"]=pd.to_datetime(df["order_date"],format="mixed")
df["order_day"]=df["order_date"].dt.day
print(df)   