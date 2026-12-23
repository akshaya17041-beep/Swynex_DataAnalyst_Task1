# Swynex Technologies – Task 1
## Retail Transaction Data Cleaning

### 1. Project Objective
To clean retail transaction records by identifying duplicate records, invalid dates and missing unit prices.

### 2. Tools Used
- Python
- PyCharm
- Pandas
- Microsoft Excel

### 3. Input Dataset
File: retail-sales-raw.csv

Original records: 525

Total columns: 8

### 4. Data Cleaning Process
1. Loaded the raw retail sales dataset using Pandas.
2. Identified and removed 25 exact duplicate records.
3. Checked invalid dates and missing unit prices.
4. Trimmed extra spaces from category labels.
5. Standardized category names.
6. Separated invalid records into a quarantine file.
7. Calculated sales revenue for valid, non-returned transactions.
8. Checked duplicate Order IDs separately and found no duplicate IDs after deduplication.

### 5. Final Results
- Original records: 525
- Duplicate records removed: 25
- Records after deduplication: 500
- Duplicate Order Ids: 0
- Valid records: 483
- Quarantined records: 17
- Invalid dates: 10
- Missing unit prices: 8
- Category labels with extra spaces: 8
- Unique standardized categories: 4
- Total sales revenue: 699180.00

### 6. Output Files
- retail-sales-cleaned.csv
- retail-sales-quarantine.csv
- quality-log.csv

### 7. Setup and Execution
1. Install Python.
2. Install the Pandas library using:
   pip install pandas
3. Place the raw dataset in the project folder.
4. Run task1_data_cleaning.py to generate the cleaned CSV, quarantine CSV and quality log.
5. Run task1_validation.py to execute the three validation cases.

### 8. Validation
Three validation cases were completed:

- T01 – Normal Input Validation: PASS
- T02 – Empty Input Validation: PASS
- T03 – Missing Unit Price Detection: PASS

Validation evidence is recorded in validation-template.csv.

### 9. Assumptions and Limitations

- Exact duplicate records are removed while retaining the first occurrence.
- Records with invalid dates or missing unit prices are quarantined.
- Returned transactions are assigned zero sales revenue.
- The supplied dataset represents a fictional practice case, not a real client engagement.
- Synthetic examples are used for empty-input and constraint-violation validation.
- The results are limited to the supplied dataset.

### 10. Conclusion
The retail dataset was cleaned, validated and separated into valid and quarantined records. The cleaned dataset and quality log were successfully generated using Python.