import pandas as pd
import numpy as np

try:
    df = pd.read_csv('Warehouse_and_Retail_Sales.csv')
except FileNotFoundError:
    print("Error: 'raw_sales_data.csv' not found. Please check the file path.")
    exit()

num_rows = len(df)
print(f"Loaded {num_rows} rows of data.")

# Define a list of mock Associate IDs (5-10 IDs are enough)
associate_ids = [f'E{i:04d}' for i in range(1001, 1011)]

# Define Bin Location IDs (e.g., Aisle-Rack-Shelf format)
bin_locations = [f'{zone}{rack}{shelf}' for zone in ['A', 'B', 'C'] for rack in range(1, 4) for shelf in range(1, 6)]
# Example: ['A11', 'A12', ..., 'C35']

# Define Defect Codes
# 0 = No Defect (90% of data)
# 1 = Mispick
# 2 = Wrong Bin
# 3 = Damage
defect_codes = [0, 1, 2, 3]

### Step 2: Generate the Mock Operational Columns

# 1. Mock Associate_ID
# Randomly assign an Associate ID to each transaction
df['Associate_ID'] = np.random.choice(associate_ids, size=num_rows)

# 2. Mock Bin_Location_ID (where the item was picked/transferred from)
df['Bin_Location_ID'] = np.random.choice(bin_locations, size=num_rows)


# 3. Mock Quality_Defect_Count (THE MOST IMPORTANT STEP)
# We need 85-90% of transactions to be perfect (Defect=0) and 10-15% to have defects.
# Use weights to control the probability of each defect type.

# Weights: 90% chance of '0', 5% chance of '1', 3% chance of '2', 2% chance of '3'
weights = [0.90, 0.05, 0.03, 0.02] 

# Generate the defect data based on the defined weights
df['Quality_Defect_Code'] = np.random.choice(defect_codes, size=num_rows, p=weights)

# ---
# Optional: Introduce an intentional bad performer (Deep Dive demonstration)
# ---
# Set associate E1001's defect code to 1 (Mispick) for a large percentage of their transactions.
# This ensures your SQL analysis will find a clear "root cause" driver.
bad_performer_id = 'E1001'
df.loc[df['Associate_ID'] == bad_performer_id, 'Quality_Defect_Code'] = np.random.choice(
    [0, 1, 2], # Only allow Mispick and Wrong Bin for the bad performer
    size=df[df['Associate_ID'] == bad_performer_id].shape[0],
    p=[0.50, 0.40, 0.10] # 40% chance of Mispick now
)

### Step 3: Save the Combined, Enhanced Dataset

# Save the final data, which is ready for SQL and Excel analysis.
df.to_csv('enhanced_operational_data.csv', index=False)

print(f"\nSuccessfully mocked operational data.")
print(f"File saved as 'enhanced_operational_data.csv'.")
print("\nFirst 5 rows of the new data (check the added columns):")
print(df.head())