DataWareHouse 
https://www.youtube.com/watch?v=HKcEyHF1U00

ETL Layer | CDC Dimentionsnal Model | TimeStamp | Star Schema | Fact & Dimentional tables 
Transactional Fact Tables v/s preloaded(Snapshot Fact Tables)
Degenrate Dimentional tables
Difference between role playing and junk dimensions 
Types of slowly changing dimensions 

Central Location to Store every Single data
transactions, sales, budgets,marketing,HR

Curated data (Transformed Data)
Data Mart - subset of the data warehouse (HR, Finance...)

CDC - Change Data Capture (select... where date > maxDate from DW.existingTable)

Staging 
	Transient - truncate the data (Most of the times we use this)
	Persistence - keep the historical data

Spark SQL - allows you to perform the work as sql. its a platform
useing databricks
	Datawarehouse (Folder) - Create a Notebook
	create compute (Spark Cluster) - its a resouces which can actually run your sql queries
	
Catalog - Databases - Tables
	CREATE DATABASE SALES;
	USE DATABASE SALES;
	CREATE TABLE ORDERS(ORDER ID PRIMARY KEY, ORDER_DATE DATE...);
	
	CREATE DATABASE SalesDWH;
	create table salesDWH.stg_sales as (select * from sales.orders)
	create view salesDWH.view_trans_sales as as
	
	surrogate keys - a false key sudo key that we create for joins
		row number or monotaclly create incremental column
	
Degenrate dimensions
key staging

Type of fact tables
	Granular/transactional Fact table - data at the most granular Leve
		1 Transaction = 1 Row
	periodic Fact Table - Snapshot fact table
		Snapshot (Montly, weekly....) aggregated data
	Accumulating Fact Table 
		1 Row  = Process (many dates Explains Journy... oID, ODate, ConfirmDate, dispacthDate)
		
Types of Dimension table
	Conformed Dimensions 
		DimProducts (will be shared by multiple facts) - FactOrders, FactCancelledOrders 
	Role Playing Dimensions 
		when we connect our fact tbale with dim table on multiple conditions
		FactOrders - OrderDate, CancelledDate (connects to Dim Date with active and inactive relationship)
	Junk Dimension
		when we have one to two values in the dimension
	Degenrate Dimension
		single column dimensions
	Slowly Changing Dimension
		Type - 0 (no change)
			1 (upsert -update, insert) - Just update value
			2 Preserve the history Effective Date (Start, End), InUse
			3 Track of the previous product





How to create a table for food inventory with expiry date ... is it goint to be SCD table?
	
	
	