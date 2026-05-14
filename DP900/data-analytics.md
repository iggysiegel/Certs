# Data Analytics

## Large-Scale Analytics Architecture

A large-scale data analytics architecture usually includes:

- Data ingestion and processing.
- Analytical data store.
- Analytical data model.
- Data visualization.

## Data Ingestion and Processing

On Azure, large-scale data ingestion is commonly implemented with pipelines that orchestrate ETL processes.

Common services:

- Azure Data Factory
- Microsoft Fabric

## Analytical Data Stores

- OLTP handles day-to-day transactions; OLAP handles analysis and reporting over large amounts of data.
- OLTP often uses normalized data for efficient writes; OLAP often uses denormalized schemas, such as star schemas, for faster queries.
- Data warehouse: a relational database where data is stored in a schema optimized for analytics instead of transactional workloads.
- Data lake: a file store, usually on a distributed file system, designed for high-performance data access.

## Batch vs Stream Processing

- Batch processing: multiple data records are collected and stored before being processed together in a single operation.
- Stream processing: a source of data is constantly monitored and processed in real time as new data events occur.
