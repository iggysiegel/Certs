# AZ900 Study Notes

## Cloud Concepts

- Availability zones are physically separate datacenters within an Azure region.
- Shared responsibility reference:

![Cloud Responsibility Model](figs/Cloud_Responsibility.png)

## Azure Architecture And Services

### Core hierarchy

- `Account -> Subscription -> Resource Group -> Resource`

### Compute and networking

- `Standard_D2s_v5`
  - `D`: VM family (general purpose)
  - `2`: number of vCPUs
  - `s`: Premium SSD storage
  - `v5`: hardware generation
- Virtual machine scale sets let you create and manage groups of identical, load-balanced VMs.
- An Availability Set keeps a small number of manually managed VMs highly available by spreading them across hardware.
- Azure Container Instances are a platform as a service (`PaaS`) offering.
- Azure ExpressRoute extends on-premises networks into the Microsoft cloud over a private connection through a connectivity provider.

### Storage

- Azure Blobs: massively scalable object storage for text and binary data; also supports big data analytics through Data Lake Storage Gen2.
- Azure Files: managed file shares for cloud or on-premises deployments.
- Azure Queues: reliable messaging between application components.
- Azure Disks: block-level storage volumes for Azure VMs.
- Azure Tables: NoSQL table option for structured, non-relational data.

### Identity

- Microsoft Entra ID is Microsoft's cloud-based identity and access management service.

## Azure Management And Governance

- Microsoft Purview is a family of data governance, risk, and compliance solutions that helps give a unified view into data.
- Azure Policy lets you create, assign, and manage policies that control or audit resources.
