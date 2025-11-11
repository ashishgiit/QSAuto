Big Dta Mock
Producer Consumer or Publisher subscriber 
Event streaming 
messaging queue like kafka or kinesis 
normal queue .. parellelism and accomodate more or fault tollorance 
streaming data

Action - Job - Stages -Tasks
  Stages - No. of wide transformation + 1
  Jobs - No of actions
  No. of cores = no of tasks (as many partitions are there those many tasks will be launched)

I have 10 partitions i want to assign CPU cores to that?
  it depends on how much fast you want to perform that job
  how critical that job is

suppose you have two wide transformations and one action in spark job with 2 GB of data. how many jobs, stage and task will be created?
  2 Wide transforamtions means 3 stages and 1 action means 1 job
  we had 2 gb of data the default block size is 120MB so we would have 16 partitions (16 Tasks)
  
Difference between colease and repartition
  
RDD and dataframe 
  
Data Skewness
how catalyst optimizer works?
  its a core component in spark
  whenever you write sql or spark sql it converts the code and fnctions into scala- analysis, logic plan, physical plan, code generation


  