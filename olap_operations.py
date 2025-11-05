import pandas as pd

# Load CSV files (adjust filenames if different)
fact_sales = pd.read_csv("./data/fact_sales.csv")
dim_time = pd.read_csv("./data/dim_time.csv")
dim_product = pd.read_csv("./data/dim_product.csv")
dim_location = pd.read_csv("./data/dim_location.csv")

# Merge them (like SQL JOINs)
merged_df = fact_sales.merge(dim_time, on="time_key") \
                      .merge(dim_product, on="product_key") \
                      .merge(dim_location, on="location_key")

# --- OLAP Operations ---

print("\n🔹 Roll-Up: Aggregate Sales by Year")
rollup = merged_df.groupby("year")["total_amount"].sum().reset_index()
print(rollup)

print("\n🔹 Drill-Down: Year → Month")
drilldown = merged_df.groupby(["year", "month"])["total_amount"].sum().reset_index()
print(drilldown)

print("\n🔹 Slice: Only Electronics Category")
slice_df = merged_df[merged_df["category"] == "Electronics"] \
                    .groupby("category")["total_amount"].sum().reset_index()
print(slice_df)

print("\n🔹 Dice: Filter Year 2025 and City in [Mumbai, Pune]")
dice_df = merged_df[(merged_df["year"] == 2025) &
                    (merged_df["city"].isin(["Mumbai", "Pune"]))] \
                    .groupby(["year", "city"])["total_amount"].sum().reset_index()
print(dice_df)

print("\n🔹 Pivot: City vs Product Sales")
pivot_df = merged_df.pivot_table(values="total_amount",
                                 index="city",
                                 columns="product_name",
                                 aggfunc="sum",
                                 fill_value=0).reset_index()
print(pivot_df)
