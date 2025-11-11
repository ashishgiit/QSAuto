03-Nov-2025 10:22

  Data Factory
  Parent Pipeline and child pipelines

  Para
  Data validation
  parameterize datasets
  for each activity
  if condition'
  hyrarchy pipeline
  pulling data directly from the apis 
  transforming data using data flows
  how to use schedule triggers 
  parent pipeline having multiple child pipeline

  Source -> ETL/ELT -> Destination
  DataFlows (spark clusters) behind the scene it runs on spark

  Resource Group -> Name, region, tags
    whatever resources we create in azure 
    Azure Datafactory
    Azure Datalake

  azure storage account
    market place -> storage Account
    redundacy -> LRS, GRS, ZRS, GZRS (one LRS and one ZRS)
    Enable Hierachical namespace - Cretes a data lake
    Containers - Source, Destination




  Data Factory
    Linked service - connection between the datasource to ADF
    Dataset - Table in Database becomes dataset in ADF
   Author tab
   Monitor
   manage - linked services (Many Connectors)- azuredatalake -  subscription 
    Connect with rest and api 
   COPY Data 
   Sync (Destination)
   
   pipeline - new pipeline - Activities - move copy, notebooks, jar, filters, foreach, if
   Change data capture 
   datasetsdata flows
   power query
   HTTP and API both are same but http is recommended
   HTTP - linked service - baseURL (base url), relative URL 
   getmetadata activity - only selected files - dataset - data lke gen2 - delimeted - select linked service - select folder for where you want to fetch the files list Array of files  - childItems.name
   nodes - on skip, success, failure, complete
   ForEach (on Success) - sequential, items (add dynamic content -  @activity('Get Metadata').output.childItems, Activities - 
      IF Condition - (activities - Expression - addDynamic conetent - @startswith(item().name, 'Fact')
        TRUE - copy date activity - source (parameterizeDataset) datalake,csv - link service -advance - parameters 
    
  New Pipeline (OnlySelectedFiles)
    GetMetaData(Act) - General, Settings, User Properties
      General - Dataset, FieldList
        DataSet - ADLGen2 - delimited Files - Linked Service - select folder
        FieldList - Argument (Child Items, Exists, Item Name, Item Type, Last Mod..)
          Child Item
    ForEach(Act) - General, Settings, Activities, User Properties
      Settings - Sequential (tick), Items
        Items - Add Dynamic Content (@activity('GetMetatData').output.childItems
      Activities - ForEach (Edit)
        if Condition(Act) - General, Activities, User properties
          Activities - Expression, True, False
            Expression - add dynamic content (@StartsWith(item().name,'Fact'))
            True - Edit
              Copy Data (Act) - General, Source, Sink, Mapping, Settings, User Properties
                Source - Source Dataset (create new parameterize dataset)
                  New - datalake - csvfile - linkedService - select Folder
                    Advanced - open this dataset (Connection, Schema, Parameters)
                      Parameters - New - Name (pFileName)
                      Connection - LinkedService, FilePath, CompressionType, Column delimiter ....
                        file path - Root/folder/add dynamic content (@dataset().pFileName)
                  Dataset properties
                    Name (pFilename - add dynamic content(@item().name)

                Sink- same as source add dynamic naming by using parameterize dataset
                