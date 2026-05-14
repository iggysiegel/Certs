# Core Data Concepts

## Data Types

Data can be classified as structured, semi-structured, or unstructured.

- Structured data: data that follows a fixed schema.
- Semi-structured data: data that has some structure, but allows variation between items. JSON is a common example.
- Unstructured data: data without a specific structure, such as documents, images, audio, video, and binary files.

## Optimized File Formats

- Avro
- ORC
- Parquet

## NoSQL Database Types

Four common NoSQL database types:

- Key-value
- Document
- Column family
- Graph

## ACID

ACID describes important properties of reliable database transactions:

- Atomicity: each transaction succeeds completely or fails completely.
- Consistency: transactions move the database from one valid state to another.
- Isolation: concurrent transactions do not interfere with each other.
- Durability: committed changes remain saved.

## Data Lakes vs Data Warehouses

- Data lake: stores raw data for flexible analysis. Often uses schema-on-read.
- Data warehouse: stores structured, processed data for fast business intelligence. Often uses schema-on-write.

## Data Roles

The three key job roles that deal with data in most organizations are:

- Database administrator
- Data engineer
- Data analyst

## Azure Data Services

Databases:

- Azure SQL: relational database service.
- Azure Cosmos DB: NoSQL database service.

Storage:

- Azure Storage: blobs, files, and data lakes.

Data pipelines and processing:

- Azure Data Factory: ETL pipelines.
- Azure Databricks: big data processing.
- Azure Stream Analytics: real-time streaming.

Analytics platforms:

- Microsoft Fabric: all-in-one analytics platform.
- Azure Data Explorer: log and large-scale query service.

Governance:

- Microsoft Purview: data catalog and lineage.
