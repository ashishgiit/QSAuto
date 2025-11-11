--------------------- 04-Nov-2025 09:44 ----------------------
Spotify Azure Data Engineering Project
Azure Data Factory | Databricks | AZ SQL DB | Unity Catalog | Logic Apps | Medallion Arch | CICD

First Watch

I will crack my dream role this year
spark, github
sql- data lake (DF) - Data Lake(Databricks) - Databricks(Delta Live Tables) - Warehouse 
bacfilling the data, incremental data, git cicid 
azure databricks - process i silver layer, unity catalog, spark structur, metadata driven pipelines, ginja liberary, delta live tables databricks asset bundles (cicd)
project requirements
  Incremental Processing 
  backfilling enabled
  stream processing
  custom utilities
  meatadata driven code
  star schema
  Git CICD Standards
  Dynamic Code

Create Github repository in Github

Resources
  Azure - Data Factory, sql server, datafactory
  categorize the services - dashboard
  manage cost,
  azure hierarchy 
  Management Group (Domain - top level)
  Subscriptions (Each department - a subscription - Different Monthly Group)
    Resource Group (Fancy name for a folder )
    Resources (Services in Azure - adls Gen2 in aws its s3)
    Storage Account (name, rg) - Its Data Lake
      Container - Folders (Enable hyrarical name spaces for folders)
        Bronze, sliver, gold
    Data Factory (Name, region, Git Configuration
      Author (Pipelines, Change data capture, dataset, data flows, power query)
      manage - Git Configure
        Owner - your username
          Repository name , collaboration branch -> Apply
    Azure SQL - You need to create a server
      Manage - Linked Services
        to sql server - azure_sql
        to data lake - adls_Gen2
          system assigned mange key (Check this later)
      New PipleLine
        Copy Activity (General, Source, ...)
          Source - Dataset
    Watermarking - we use json files to store our watermarks
        
    Logic App (For notifications of pipelines) - Its like an API
      Logic App Designer
        Add a tirgger
    
    Databricks
      Managed resource group - do not touch it
      access connectors (service) is required to connect to data lake
      Extrnal and managed tables 
      managed table - stored in databricks native (unity catalog - unity metastore - storage Account
      manage account 
      asset bundles
        df=spark.read.format("parquet").load("abfss://container@storageAccount/file")
      Autoloader
        Spark structured streaming - to load automatic data 
        spark wrap above in autoloader
        checkpoint directory - roksDB (Idempotency behaviour)
        schema Evolution 
        Autoloader
          df_user = spark.readStream.format("cloudFiles"
        Delta format  
          df.writeStream.format("delta").outputMode("append").option(
        
        Business Views
          JINJA templating library
          
        SCD Types 6 Types usually we use type 2 or 3
          Products - auto cdc delta tables
          metadata driven solutions (use this) JINja templating and autocdc
        delta live tables 
        
        Asset Bundles
          Integration for deployment 