# Azure-Style Document Processing Data Pipeline

## Project Overview

This project simulates a production-style document processing data pipeline designed to ingest compressed document batches, transform and validate structured data, and generate business-ready reporting outputs.

The pipeline demonstrates core data engineering practices including ETL design, data quality validation, workflow automation, structured logging, and SQL persistence.

This project was built to demonstrate practical capabilities in Python data engineering workflows aligned with modern cloud data platform patterns.

---

## Business Problem

Organisations frequently receive large batches of structured and semi-structured documents such as:

- Financial invoices
- Compliance reports
- Regulatory submissions
- Operational datasets

These documents often contain:

- Missing data
- Structural inconsistencies
- Duplicate records
- Invalid values

Manual processing is slow and error-prone.

This pipeline demonstrates how document ingestion can be automated to:

- Improve data quality
- Detect anomalies automatically
- Produce clean reporting outputs
- Enable downstream analytics

---

## Architecture

Pipeline workflow:

ZIP Document Batches  
↓  
Extraction Engine (zipfile + pandas)  
↓  
Transformation Layer  
↓  
Validation Engine  
↓  
SQL Storage  
↓  
Excel Reporting Output  

---

## Tech Stack

Python Libraries:

- pandas → Data transformation
- zipfile → Document ingestion
- xlsxwriter → Excel reporting
- SQLAlchemy → SQL loading
- logging → Pipeline monitoring

Data Engineering Concepts:

- ETL pipeline design
- Data quality validation
- Batch processing
- Data lineage tracking
- Structured logging
- Workflow automation

Storage:

- SQLite (simulating warehouse layer)

---

## Pipeline Features

### Document Ingestion

- Processes compressed document batches
- Tracks batch origin
- Tracks source document file

### Data Transformation

- Column normalization
- Type enforcement
- Duplicate removal
- Missing value handling

### Data Validation

Validation rules detect:

- Missing client identifiers
- Negative financial values
- Future transaction dates
- Invalid currencies
- Missing dates

Errors are classified by severity.

### Reporting

Pipeline automatically generates:

Excel report containing:

- Clean dataset
- Validation errors
- Data quality summary

Includes:

- Conditional formatting
- Structured headers
- Filters
- Summary metrics

### SQL Persistence

Pipeline loads data into SQL tables:

documents  
validation_errors  

This simulates warehouse ingestion.

### Logging

Pipeline execution logs:

- Batch processing events
- Record counts
- Validation counts
- Completion status

---

## Project Structure
