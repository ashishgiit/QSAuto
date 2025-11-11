PySpark


interview - https://www.youtube.com/watch?v=-iMhSpP77F8
  coading practice
    convert the column to date type from string and other things
    to_date
    
  First date user wise from badminton
    select userid, min(date) as firstDate
    from users group by userid
  df_final = df.select("userid", "login_date").groupBy("userid").aggr(f_min("login_date")).alias("first_login)

  in window function we loose the other columns
    WindowSpec = Window.partitionBy("userId").orderBy("loginDate")
    dfT = df.withColumn("rno",row_number().over(windowSpec)).filter(col("row_number")==1)

  collect list and collect set - concat


  No of  games played until that day - cumalative till the current row (lead, lag)
    Window_spec = Window.partitionBy("player").orderBy("Date")
    finalDf = df.withColumn("gamePlayedTill", f_sum("gamePlayed").over(window_spec))

  use rowsBetween when you want to go above some rows (-2, Window.currentRow) or Window.unboundedPreceeding
    
  Rolling Average last 7 days
    window_spec = Window.partitionBy("UserName").orderBy("Date").rowsBetween(-7*46400,0)
    find_df = df.withColumn("movingAvg", _avg("games_played").over(window_spec))
    before applying rowBetween convert the column to timestamp
      df.df.withColumn("game_ts", unix_timestamp("game_date"))
    
  if the player played just next day of buying a bat
    Window_spec = Window.partitionBy("userid").orderBy("Orderdate")
    df_with_minDate = df.withColumn("first_purchse",lead("order_date").over(Window_spec))\
      .withColumn("next_purchase", _min("order_date").over(window_spec))\
      .filter(datediff(col("next_purchase"),col("first_purchase"))==1)
    
Interview - https://www.youtube.com/watch?v=gRZSwbsQVNE
  Honeywell - 2.5 years
  azure event hub gets the data from IOT server stores in datalake
  How to manage the late arriving tables
    watermarking functions waiting period

  you have 1000 tb of data, what kind of cluster configuration and thumb rule
  CPU cores memory, Executors within each node they are properly distributed so that we can make full use of them, 
    on keep memory, off keep memory - based on amount of data and the transformations we are going to perfom on the data we can make use of those 
    bottelneck - resolved used by always on cluster available
    Out of memory issues in the logs -- how to backtrace and steps to follow
    colese, vacum optimized -- optimization techniques
    spark code level optimizations
    Optimize load or command
    join categories - broadcast join,sort merge bucket join
    reduce the skewness the data 
    column pruning
    as soon as there is data in on prim DB 
      you need to take it in data lake and then show in Dashboard
      

Interview - https://www.youtube.com/watch?v=iATwReHr85o


Spark - https://youtu.be/iXVIPQEGZ9Y
  Worker = CPU
    Each CPU has Cores
      no. of cores can decide no. of tasks
      data will be splitted into partitions. 1 partition for 1 task  
  Job, Stage, tasks

  %fs ls dbfs:/FileStore - List down the files



------------Databricks exam-------------
  group by
  multiple columns

  primary benefit of gold layer


  silver layer used for?
    clean enriched and validated data
    duplicates remove 
    
  data set of events medelion architecture 
    history

  databricks log file which format
    json format

  set of tasks schedulled in piple line one task failed you need to fix it - how will you repair
    repair, restart , resque
    rescue - will start only the task which got 
    
  databricks notebook sql program and python program

  clustering
  partitioning 

  create a table

  notebook size - maximum size
    in mb?

  python me program likha hua hai usko run kiya to cost saving me kaise hoga
    spot instance
    
  workflow bana diya delta live table ka ... ek table ka source janna hai vo kahan 
    data leaniage?, table and reports?
    
    notebook debugger runtime varibale where you will look for

  Platform, development and ingestion, governance, pipelining


Course 4 hours Ansh lamba https://www.youtube.com/watch?v=7pee6_Sq3VY
  
  1TB Data process
  Every spark has a cluster manager 
    it will treat 1 machine as driver machine/program
    when we submit the code cluster manager creates a driver program 
      driver program breaks down the process into small tasks and give info what needs to happen
      now that info goes to cluster manager. it also have no. of machines required to handle the tasks
      it will create worker nodes 
      worker nodes has executor
        then worker node does the processing and returs the data 
      driver will never do the processing only the instructions 
  Mount locations in databricks
  read data in databricks
  service principle - application which have the access to read the data. 
  
  azure we create secret and databricks we create secret scope
  create keyvault service
    before assign a key vault admin role to yourself
    create a secret
    databrickslink#secrets/createScope
    

  
  



------------------------------------------------------------
Points
In aggr you will loose the other columns just the aggrby and aggration
But in window function you get the other columns you can filter the data after for aggregated value

DBT - while dealing with ELT Approach - Data Built tools

spark config while creating a cluster?



select Person, dense_rank() partitionBy(type order by TYPE desc) over 
from persons 


ends here