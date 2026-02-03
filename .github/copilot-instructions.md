# Copilot Instructions for FriskvårdsCentrum ETL Pipeline

## Overview
This project implements an ETL (Extract, Transform, Load) pipeline for analyzing gym booking data. The main components include data extraction from CSV files, data cleaning and transformation, and loading the processed data into a SQLite database.

## Architecture
- **Data Sources**: The pipeline reads data from `friskvard_data.csv` and `friskvard_validation.csv`.
- **Data Processing**: The main processing logic is contained within `friskvard_etl_pipeline.py`, which handles data extraction, cleaning, and loading.
- **Database**: Processed data is stored in `friskvard_pipeline.db`.

## Key Workflows
- **Running the ETL Pipeline**: Execute `friskvard_etl_pipeline.py` to run the entire ETL process. This includes reading data, cleaning it, and saving it to the database.
- **Data Cleaning**: The `clean_data` function standardizes column names, removes empty rows, and fills missing values based on specific rules.

## Project Conventions
- **Data Dictionary**: A dictionary is maintained within the script to describe the data fields, which can be referenced for understanding the data structure.
- **Visualization**: The project uses `matplotlib` and `seaborn` for data visualization, with specific plots for attendance rates and average ratings.

## Integration Points
- **SQLite Database**: The cleaned data is loaded into a SQLite database, allowing for further analysis and querying.
- **External Libraries**: The project relies on `pandas`, `numpy`, `matplotlib`, and `seaborn` for data manipulation and visualization. Ensure these libraries are installed in your Python environment.

## Examples
- To visualize attendance rates by weekday, the script generates a bar plot using `seaborn`.
- The average rating per training session is also visualized, providing insights into member feedback.

## Conclusion
This document serves as a guide for AI coding agents to understand the structure and functionality of the ETL pipeline. For further details, refer to the code comments and the data dictionary within the script.