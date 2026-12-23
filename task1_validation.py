import pandas as pd

# Load the datasets
raw_df = pd.read_csv("retail-sales-raw.csv")

cleaned_df = pd.read_csv("retail-sales-cleaned.csv")

quarantine_df = pd.read_csv("retail-sales-quarantine.csv")

# T01 - Normal Input Validation

print("T01 - Normal Input Validation")

print("Original Records:", len(raw_df))

print("Cleaned Records:", len(cleaned_df))

print("Quarantined Records:", len(quarantine_df))



# T02 - Empty Input Validation

print("\nT02 - Empty Input Validation")

# Create an empty CSV file for testing
with open("empty_test_input.csv", "w") as file:
    pass

# Check how Python handles the empty file
try:
    empty_df = pd.read_csv("empty_test_input.csv")

    print("Test Result: Unexpectedly loaded an empty file")

except pd.errors.EmptyDataError:
    print("Test Result: Empty input detected successfully")
    print("Status: PASS")


# T03 - Missing Unit Price Detection

print("\nT03 - Missing Unit Price Detection")

# Create a sample record with missing unit_price
test_data = {
    "order_id": ["ORD-TEST01"],
    "date": ["2026-12-20"],
    "region": ["North"],
    "category": ["Office"],
    "quantity": [5],
    "unit_price": [None],
    "unit_cost": [50.0],
    "returned": [0]
}

test_df = pd.DataFrame(test_data)

# Check for missing unit price
invalid_price = test_df["unit_price"].isna()

# Verify the constraint
if invalid_price.any():
    print("Test Result: Missing unit price detected successfully")
    print("Status: PASS")
else:
    print("Test Result: Missing unit price was not detected")
    print("Status: FAIL")

# Additional Data Quality Inspection
# Check duplicate Order IDs after cleaning

print("\nDuplicate Order ID Inspection:")

duplicate_order_ids = cleaned_df['order_id'].duplicated().sum()

print("Duplicate Order IDs:", duplicate_order_ids)

