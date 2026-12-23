import pandas as pd

# Load the original dataset
df = pd.read_csv("retail-sales-raw.csv")

# Display original row count
print("Original row count:", len(df))

# Identify exact duplicate records
duplicates = df.duplicated()

print("Number of duplicate records:", duplicates.sum())

# Remove exact duplicates, keeping the first copy
df_cleaned = df.drop_duplicates(keep="first")

# Display cleaned row count
print("Row count after removing duplicates:", len(df_cleaned))

# Check duplicate Order IDs
duplicate_order_ids = df_cleaned['order_id'].duplicated().sum()

print("Duplicate Order IDs:", duplicate_order_ids)

# Display column names
print("\nColumn names:")
print(df_cleaned.columns.tolist())

# Display first 5 records
print("\nFirst 5 records:")
print(df_cleaned.head())

# Check invalid dates
df_cleaned['date'] = pd.to_datetime(
    df_cleaned['date'],
    format='%Y-%m-%d',
    errors='coerce'
)

invalid_dates = df_cleaned['date'].isna().sum()

# Check missing unit prices
missing_prices = df_cleaned['unit_price'].isna().sum()

# Check category spaces
category_spaces = (
    df_cleaned['category'] != df_cleaned['category'].str.strip()
).sum()

print("\nData Quality Inspection:")
print("Invalid dates:", invalid_dates)
print("Missing unit prices:", missing_prices)
print("Category labels with extra spaces:", category_spaces)

# Identify invalid records

invalid_date = df_cleaned['date'].isna()

missing_price = df_cleaned['unit_price'].isna()

# Combine both conditions
quarantine_condition = invalid_date | missing_price

# Separate quarantined records
quarantine_df = df_cleaned[quarantine_condition].copy()

# Separate valid records
valid_df = df_cleaned[~quarantine_condition].copy()

# Display results
print("\nRecord Separation:")
print("Total records after duplicate removal:", len(df_cleaned))
print("Quarantined records:", len(quarantine_df))
print("Valid records:", len(valid_df))

# Clean and standardize category labels
valid_df['category'] = (
    valid_df['category'].str.strip().str.title()
)

# Display standardized categories
print("\nStandardized Category Names:")
print(valid_df['category'].unique())

# Check remaining inconsistencies
print("Number of categories:", valid_df['category'].nunique())

# Calculate revenue for non-returned transactions

valid_df['sales_revenue'] = 0.0

not_returned = valid_df['returned'] == 0

valid_df.loc[not_returned, 'sales_revenue'] = (
    valid_df.loc[not_returned, 'quantity'] *
    valid_df.loc[not_returned, 'unit_price']
)

# Display results
print("\nSales Revenue Calculation:")
print(valid_df[['order_id', 'quantity', 'unit_price',
                'returned', 'sales_revenue']].head(10))

print("\nTotal Sales Revenue:",
      valid_df['sales_revenue'].sum())

# Save cleaned dataset
valid_df.to_csv("retail-sales-cleaned.csv", index=False)

# Save quarantined records
quarantine_df.to_csv("retail-sales-quarantine.csv", index=False)

# Create quality log
quality_log = pd.DataFrame({
    'Metric': [
        'Original Records',
        'Exact Duplicates Removed',
        'Duplicate Order IDs',
        'Records After Deduplication',
        'Valid Records',
        'Quarantined Records',
        'Invalid Dates',
        'Missing Unit Prices',
        'Category Labels with Extra Spaces',
        'Total Sales Revenue'
    ],
    'Value': [
        len(df),
        int(duplicates.sum()),
        int(df_cleaned['order_id'].duplicated().sum()),
        len(df_cleaned),
        len(valid_df),
        len(quarantine_df),
        int(invalid_dates),
        int(missing_prices),
        int(category_spaces),
        valid_df['sales_revenue'].sum()
    ]
})

quality_log.to_csv("quality-log.csv", index=False)

print("\nFiles saved successfully!")