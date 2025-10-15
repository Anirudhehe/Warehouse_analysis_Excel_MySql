# Warehouse and Retail Sales Analysis Project

This project provides a comprehensive analysis system for warehouse and retail operations, focusing on quality control, sales tracking, and operational efficiency metrics.

## Project Structure

```
├── Data/
│   ├── enhanced_operational_data.csv       # Enhanced dataset with operational metrics
│   ├── mock_data.py                        # Script to generate mock operational data
│   ├── rename.py                           # Utility script for file operations
│   └── Warehouse_and_Retail_Sales.csv      # Raw sales data
├── Queries & Results/
│   ├── top_defect_associate.csv           # Analysis of associates with highest defects
│   ├── top_defect_bin.csv                 # Analysis of bin locations with most issues
│   ├── warehouse_queries.sql              # SQL queries for data analysis
│   └── weekly_transaction_defect_tracking.csv # Weekly defect tracking results
└── Reporting_Excel/                        # Directory for Excel-based reports
```

## Features

### 1. Data Generation and Processing

- Mock data generation system for testing and development
- Supports multiple operational metrics:
  - Associate performance tracking
  - Bin location efficiency
  - Quality defect monitoring
  - Sales and transfer tracking

### 2. Quality Control Metrics

Tracks three types of quality defects:

- Mispick (Code 1)
- Wrong Bin (Code 2)
- Damage (Code 3)

### 3. Analysis Capabilities

#### Associate Performance Analysis

- Identifies top 5 associates with highest defect rates
- Calculates total transactions and defect percentages
- Enables targeted training and feedback

#### Bin Location Analysis

- Tracks problematic bin locations
- Identifies areas needing auditing or improved signage
- Monitors wrong bin error frequency

#### Weekly Business Review (WBR) Metrics

- Weekly aggregation of quality defects
- Trend analysis for operational performance
- Transaction volume tracking

## Data Structure

The operational data includes the following key fields:

- YEAR and MONTH
- SUPPLIER information
- ITEM details (CODE, DESCRIPTION, TYPE)
- Sales metrics (RETAIL_SALES, WAREHOUSE_SALES)
- Operational metrics (RETAIL_TRANSFERS)
- Quality control (Associate_ID, Bin_Location_ID, Quality_Defect_Code)

## Usage

### Data Generation

```python
python Data/mock_data.py
```

This will generate enhanced operational data with mock metrics for testing and analysis.

### Running Analysis

1. Import the enhanced operational data into your SQL database
2. Execute queries from `warehouse_queries.sql` for analysis
3. Review generated reports in the Results directory

## Requirements

- Python 3.x
- pandas
- numpy
- SQL Database (compatible with standard SQL syntax)

## Analysis Outputs

The project generates several key analysis files:

1. `top_defect_associate.csv`: Identifies associates needing additional training
2. `top_defect_bin.csv`: Highlights problematic storage locations
3. `weekly_transaction_defect_tracking.csv`: Provides trend analysis for quality metrics

## Data Quality

- Base data includes 90% defect-free transactions
- 10% distributed across different defect types
- Intentional patterns included for testing analysis effectiveness

## Note

This project includes mock data generation capabilities for development and testing purposes. In production, replace mock data with actual operational data while maintaining the same structure.
