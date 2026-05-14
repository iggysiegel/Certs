# Non-Relational Data

## Azure Blob Storage

Azure Blob Storage is for unstructured data stored as binary large objects.

- Blobs are stored in containers.
- Folders are virtual.

Blob types:

- Block blob: normal file.
- Page blob: fixed 512-byte pages.
- Append blob: logs.

Blob storage tiers:

- Hot
- Cool: 30 days.
- Cold: 90 days.
- Archive: 180 days, must be rehydrated before access.

A lifecycle management policy can automatically move a blob from Hot to Cool, then to Cold, and finally to Archive.

## Data Lake Storage

Azure Data Lake Storage Gen2 has a hierarchical storage system.

OneLake is a single, unified, logical data lake designed for an entire organization.

## Azure Files

Azure Files is used to create cloud-based network shares.

Azure Files supports:

- Server Message Block (SMB)
- Network File System (NFS)

## Azure Table Storage

Azure Table Storage is a NoSQL storage solution that uses tables containing key-value data items.
