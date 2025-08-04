import pandas as pd
df = pd.read_csv(r"C:\Users\Farsina\Downloads\data analytics\Test.csv")
print(df.head)

print("original shape:\n", df.shape)
print("missing values per column:\n", df.isnull().sum())

df['Item_Weight']=df['Item_Weight'].fillna(0)
df['Outlet_Size']=df['Outlet_Size'].fillna("Unknown")
print("missing values per column:\n", df.isnull().sum())

df.drop_duplicates(inplace=True)
print("after deleting duplicates:", df.shape)

df['Outlet_Location_Type']=df['Outlet_Location_Type'].str.upper().str.strip()

df.columns=df.columns.str.lower().str.replace("Item_Type", "Itemtype")

df['item_mrp']=df['item_mrp'].astype('float')

df['created_date']=pd.to_datetime("2023-01-01")

df.to_csv("cleaned_dataset.csv", index=False)
print("cleaned dataset saved as 'cleaned_dataset.csv'")

print("\nSummary:")
print("- cleaned missing values")
print("- removed duplicates")
print("- standardized text")
print("- renamed columns")
print("- fixed data types")
