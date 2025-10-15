import pandas as pd

df = pd.read_csv('enhanced_operational_data.csv')

print(df.columns)

df = df.rename(columns={'ITEM CODE':'ITEM_CODE','ITEM DESCRIPTION':'ITEM_DESCRIPTION','ITEM TYPE':'ITEM_TYPE','RETAIL SALES':'RETAIL_SALES','RETAIL TRANSFERS':'RETAIL_TRANSFERS','WAREHOUSE SALES':'WAREHOUSE_SALES'})

df.to_csv('warehouse_and_retail_sales.csv', index=False)