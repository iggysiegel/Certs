# Relational Data

## Normalization

Normalization is the process of organizing data to reduce duplication and improve consistency.

- Separate each entity into its own table.
- Separate each discrete attribute into its own column.
- Uniquely identify each entity instance using a primary key.
- Use foreign key columns to link related entities.

## SQL Command Types

Data Definition Language:

- CREATE
- ALTER
- DROP
- RENAME

Data Control Language:

- GRANT
- DENY
- REVOKE

Data Manipulation Language:

- SELECT
- INSERT
- UPDATE
- DELETE

## Views

A view is a virtual table based on the results of a SELECT query.

```sql
CREATE VIEW Deliveries
AS
SELECT o.OrderNo, o.OrderDate,
       c.FirstName, c.LastName, c.Address, c.City
FROM Order AS o JOIN Customer AS c
ON o.Customer = c.ID;
```

## Stored Procedures

A stored procedure defines SQL statements that can be run on command.

```sql
CREATE PROCEDURE RenameProduct
	@ProductID INT,
	@NewName VARCHAR(20)
AS
UPDATE Product
SET Name = @NewName
WHERE ID = @ProductID;
---
EXEC RenameProduct 201, 'Spanner';
```

## Indexes

An index is a sorted structure on a table column that lets the database quickly locate rows.

```sql
CREATE INDEX idx_ProductName
ON Product(Name);
```

## Azure SQL Options

- SQL Server on Azure VM: IaaS.
- Azure SQL Managed Instance: PaaS, full SQL Server instance.
- Azure SQL Database: fully managed PaaS, just a database.
