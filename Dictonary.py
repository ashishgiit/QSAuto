Pyspark dictionary
  
  | Term                            | Meaning (short & clear)                                                           |
  | ------------------------------- | --------------------------------------------------------------------------------- |
  | Apache Spark                | Distributed in-memory data processing framework for big data.                     |
  | Databricks                  | Cloud platform built on Spark for data engineering, ML, and analytics.            |
  | Azure Synapse               | SQL-based data warehouse for analytics and BI; often used with Databricks.        |
  | Cluster                     | Group of machines (nodes) working together to process data.                       |
  | Cluster Manager             | Allocates resources to Spark (YARN, Databricks, Kubernetes).                      |
  | Driver                      | The boss — runs main Spark code, plans tasks, collects results.                   |
  | Executor                    | The worker — executes tasks assigned by the driver.                               |
  | Core                        | A CPU thread on an executor — can handle one task at a time.                      |
  | Task                        | The smallest unit of work in Spark (processes one partition).                     |
  | Partition                   | A chunk of data that a single task processes.                                     |
  | Job                         | One complete Spark action (e.g. .count(), .write()).                          |
  | Stage                       | A phase in a job where all tasks can run without shuffle.                         |
  | Shuffle                     | Data movement across executors (happens in joins, groupBy).                       |
  | Lazy Evaluation             | Spark builds the plan first, executes only when an action is called.            |
  | Transformation              | Defines what to do (e.g., filter, join, select). Doesn’t run immediately. |
  | Action                      | Triggers execution (e.g., count(), show(), write()).                        |
  | SparkContext / SparkSession | The entry point to Spark.                                                         |

  ## 🧩 Data Abstractions

  | Term                                    | Meaning                                                                     |
  | --------------------------------------- | --------------------------------------------------------------------------- |
  | RDD (Resilient Distributed Dataset) | Low-level data structure; immutable, fault-tolerant distributed collection. |
  | DataFrame                           | Higher-level table-like abstraction built on RDDs; optimized by Catalyst.   |
  | Dataset                             | Typed version of DataFrame (mainly in Scala/Java).                          |
  | Catalyst Optimizer                  | Spark’s brain — rewrites your query plan for performance.                   |
  | Physical Plan                       | The final execution plan Spark runs after optimization.                     |
  | Logical Plan                        | The unoptimized plan before Catalyst steps in.                              |

  ## ⚙️ Execution & Tuning

  | Term                                  | Meaning                                                              |
  | ------------------------------------- | -------------------------------------------------------------------- |
  | Parallelism                       | How many tasks run at once; depends on number of partitions & cores. |
  | Partition Size                    | Amount of data handled per task (optimal: 128–512 MB).               |
  | spark.sql.shuffle.partitions      | Number of shuffle partitions (default 200).                          |
  | spark.sql.files.maxPartitionBytes | Max size of each partition during read (default 128 MB).             |
  | Adaptive Query Execution (AQE)    | Spark dynamically optimizes joins and partitions at runtime.         |
  | Broadcast Join                    | Small dataset is sent to all executors to avoid shuffle.             |
  | Shuffle Join                      | Both datasets are large → data must be shuffled.                     |
  | Coalesce()                        | Reduces number of partitions (merges smaller ones).                  |
  | Repartition()                     | Redistributes data evenly into more/less partitions.                 |
  | Persist() / Cache()               | Keeps data in memory/disk for reuse in next stages.                  |
  | Accumulator                       | Shared counter variable across executors (for metrics).              |
  | Broadcast Variable                | Shared read-only variable available to all executors.                |

  ## 💾 Delta Lake & Storage

  | Term                 | Meaning                                                              |
  | -------------------- | -------------------------------------------------------------------- |
  | Data Lake        | Central storage (e.g., ADLS, S3) for raw and processed data.         |
  | Bronze Layer     | Raw data zone — uncleaned, unvalidated data.                         |
  | Silver Layer     | Cleaned, transformed, and joined data ready for analytics.           |
  | Gold Layer       | Aggregated, business-ready data for reporting.                       |
  | Delta Table      | Parquet + transaction log; supports ACID transactions & time travel. |
  | _delta_log       | Folder that stores Delta transaction metadata.                       |
  | ACID             | Atomic, Consistent, Isolated, Durable — ensures data reliability.    |
  | Time Travel      | Query older versions of Delta tables.                                |
  | Z-Ordering       | Clustering files on multiple columns for faster reads.               |
  | Optimize Command | Rewrites Delta files to merge small files & improve read speed.      |
  | Vacuum Command   | Cleans up old Delta files not needed anymore.                        |
  ## 🔧 Cluster Sizing & Performance

  | Term                         | Meaning                                                  |
  | ---------------------------- | -------------------------------------------------------- |
  | Autoscaling Cluster      | Adjusts number of nodes based on workload.               |
  | Executor Memory          | RAM available to each executor for processing data.      |
  | Executor Cores           | Number of parallel tasks an executor can run.            |
  | Driver Memory            | RAM for the driver (manages metadata & job planning).    |
  | Task Parallelism Formula | Total Data (GB) / Partition Size (GB per task) = # Tasks |
  | Waves of Execution       | Rounds of task execution = Total Tasks / Total Cores     |
  | Skewed Data              | Uneven data distribution → some tasks take longer.       |
  | Data Skipping            | Delta optimization: reads only relevant files.           |
  | Z-Order Clustering       | Groups related data together across multiple columns.    |

  ## 💥 Misc & Mental Models

  | Concept                | Analogy                             |
  | ---------------------- | ----------------------------------- |
  | Driver             | Project Manager / Brain             |
  | Executor           | Employee doing the work             |
  | Core               | Worker’s hands                      |
  | Task               | One to-do item / job unit           |
  | Partition          | One box of data                     |
  | Shuffle            | Moving data trucks between offices  |
  | Broadcast Variable | Memo shared with everyone           |
  | Catalyst Optimizer | Efficiency consultant               |
  | Job                | Whole project                       |
  | Stage              | Phase of project between shuffles   |
  | Action             | Final approval to execute           |
  | Transformation     | Drafting the plan                   |
  | Cache()            | Keeping docs on your desk for reuse |

  ## ⚡️ Command/Config Flashcards

  | Config / Command                                              | What It Does                                   |
  | ------------------------------------------------------------- | ---------------------------------------------- |
  | spark.conf.set("spark.sql.shuffle.partitions", 4000)        | Controls number of shuffle partitions.         |
  | spark.conf.set("spark.sql.files.maxPartitionBytes", "512m") | Controls read partition size.                  |
  | .repartition(200)                                           | Redistribute data evenly into 200 partitions.  |
  | .coalesce(10)                                               | Merge data into fewer partitions (no shuffle). |
  | .cache()                                                    | Store DataFrame in memory for reuse.           |
  | .persist(StorageLevel.DISK_ONLY)                            | Cache data to disk instead of memory.          |
  | broadcast(df)                                               | Force broadcast join.                          |
  | OPTIMIZE delta_table ZORDER BY (col1, col2)                 | Organize Delta data for faster reads.          |
  | VACUUM delta_table RETAIN 168 HOURS                         | Remove old data files after 7 days.            |
 
SPARK TRANSFORMATION & EXECUTION DICTIONARY (Ashish v3.0)

  ---

  ## 🧩 Transformation Types

  | Term                      | Meaning                                                                               | Key Behavior                                      |
  | ------------------------- | ------------------------------------------------------------------------------------- | ------------------------------------------------- |
  | Transformation        | Operation that defines how to modify existing data (but doesn’t execute immediately). | Lazy — only runs when an action is triggered.  |
  | Narrow Transformation | Each output partition depends on one input partition.                             | No shuffle needed. Faster.                        |
  | Wide Transformation   | Output partition depends on multiple input partitions.                            | Shuffle occurs (data movement).
  | Lazy Evaluation       | Spark builds a DAG instead of executing transformations right away.               | Execution starts only when an *action* is called. |
  | Action                | Triggers actual computation and returns a result to the driver or writes data.        | Executes all pending transformations.             |
 
  ## 🔹 Examples of Narrow Transformations

  | Transformation    | Description                                                        |
  | ----------------- | ------------------------------------------------------------------ |
  | map()           | Applies a function to each element (one-to-one).                   |
  | filter()        | Keeps elements matching a condition.                               |
  | flatMap()       | Maps each input to multiple outputs (still from one partition).    |
  | mapPartitions() | Operates on one partition at a time.                               |
  | union()         | Combines two datasets without shuffle (if partition counts match). |
  | sample()        | Randomly samples records within each partition.                    |
  | coalesce()      | Merges multiple partitions into fewer ones *without shuffle*.      |
  | withColumn()    | Adds or transforms columns; narrow if independent.                 |

  💡 Analogy:
  Each worker (partition) finishes its task independently, no cross-talk.
  → “Work locally, no team meetings.”

  ---

  ## 🔸 Examples of Wide Transformations

  | Transformation     | Description                                                         |
  | ------------------ | ------------------------------------------------------------------- |
  | groupByKey()     | Groups data by key → triggers shuffle.                              |
  | reduceByKey()    | Combines values by key (shuffle + combine).                         |
  | join()           | Joins datasets on a key → always involves shuffle unless broadcast. |
  | distinct()       | Removes duplicates → shuffle required.                              |
  | repartition()    | Redistributes data evenly across partitions → shuffle.              |
  | sortByKey()      | Sorts dataset globally → shuffle.                                   |
  | groupBy()        | Similar to groupByKey, on DataFrames.                             |
  | orderBy()        | Sorts across the cluster (shuffle).                                 |
  | dropDuplicates() | Removes duplicates by key → shuffle.                                |
  | aggregateByKey() | Combines values by key (shuffle).                                   |

  💡 Analogy:
  Each worker (partition) must exchange data with others to finish the job.
  → “Team meeting required — shuffle time.”

  ---

  ## 🚚 Shuffle Operations

  | Term                  | Meaning                                               | Why It’s Costly                               |
  | --------------------- | ----------------------------------------------------- | --------------------------------------------- |
  | Shuffle           | Data redistribution across executors between stages.  | Involves disk I/O + network I/O.              |
  | Shuffle File      | Intermediate data written by map tasks to local disk. | Large number of small files hurt performance. |
  | Shuffle Partition | New set of partitions created after shuffle.          | Controlled by spark.sql.shuffle.partitions. |
  | Shuffle Read      | Data pulled from other executors for processing.      | Expensive — impacts GC and network.           |
  | Shuffle Write     | Data written to local disk before being fetched.      | Can fill up executor disks if not tuned.      |

  💡 Rule of Thumb:
  Avoid unnecessary shuffles — group operations smartly, or use broadcast() for smaller joins.

  ---

  ## ⚙️ Actions — The Triggers

  | Action               | What It Does                                             |
  | -------------------- | -------------------------------------------------------- |
  | count()            | Counts number of records.                                |
  | collect()          | Brings all data to the driver (⚠️ risky for large data). |
  | show()             | Displays top N rows (safe).                              |
  | take(n)            | Returns first n rows.                                    |
  | save() / write() | Persists data to disk or table.                          |
  | reduce()           | Aggregates all elements using a function.                |
  | foreach()          | Runs a function on each element (side effects).          |
  | saveAsTextFile()   | Writes RDD to text files.                                |
  | saveAsTable()      | Saves DataFrame as a managed/external table.             |

  💡 Actions end the laziness.
  They make Spark run your DAG from start to finish.

  ---

  ## 🧠 Execution DAG (Directed Acyclic Graph)

  | Concept            | Description                                                |
  | ------------------ | ---------------------------------------------------------- |
  | Stage          | Group of tasks that can be executed together (no shuffle). |
  | Task           | Unit of work that processes one partition in a stage.      |
  | Job            | One complete action = multiple stages.                     |
  | Narrow Stage   | Stage with no shuffle — straight execution.                |
  | Wide Stage     | Stage after shuffle boundary.                              |
  | DAG Scheduler  | Converts logical plan into stages.                         |
  | Task Scheduler | Assigns tasks to executors.                                |

  💡 Analogy:

  * Job = whole project
  * Stage = project phase
  * Task = one employee’s work packet

  ---

  ## 🔍 Join Types & Behavior

  | Join Type                  | Shuffle Behavior  | Notes                                          |
  | -------------------------- | ----------------- | ---------------------------------------------- |
  | Broadcast Join         | ❌ No shuffle      | Small dataset broadcasted to all executors.    |
  | Shuffle Hash Join      | ✅ Yes             | Hash-based join, both datasets shuffled.       |
  | Sort Merge Join        | ✅ Yes             | Sorts + merges, default for big data.          |
  | Bucket Join            | ❌ Partial shuffle | If data is bucketed by join keys.              |
  | Skew Join Optimization | ✅ Smart shuffle   | Splits large partitions to handle skewed keys. |

  💡 Key Rule:
  Broadcast small, shuffle big.

  ---

  ## 🧱 Partition Management

  | Term                                  | Description                                           |
  | ------------------------------------- | ----------------------------------------------------- |
  | Partitioning                      | Dividing data for parallelism.                        |
  | Default Partition Size            | ~128 MB per task.                                     |
  | spark.sql.files.maxPartitionBytes | Controls partition size while reading.                |
  | spark.sql.shuffle.partitions      | Sets number of shuffle partitions (default 200).      |
  | repartition()                     | Increases/decreases partitions with shuffle.      |
  | coalesce()                        | Reduces partitions without shuffle.               |
  | Skewed Partition                  | Partition with significantly more data than others.   |
  | Salting                           | Technique to split skewed keys using random suffixes. |

  💡 Goal:
  Balanced partitions = all cores busy = full cluster utilization.

  ---

  ## 💾 Persistence & Storage Levels

  | Method                                   | Description                                                  |
  | ---------------------------------------- | ------------------------------------------------------------ |
  | .cache()                               | Stores data in memory (default).                             |
  | .persist(StorageLevel.MEMORY_AND_DISK) | Keeps in memory if possible, else spills to disk.            |
  | .persist(StorageLevel.DISK_ONLY)       | Stores only on disk (useful for large intermediate results). |
  | .unpersist()                           | Manually clears cached data.                                 |

  💡 Cache smartly.
  Only cache if reused multiple times — otherwise, you’re just wasting memory.

  ---

  ## 🧠 Execution Flow Summary

  
  Transformations  →  Logical Plan  →  Optimizer (Catalyst)
  → Physical Plan  →  DAG  →  Stages  →  Tasks  →  Results
  

  💡 *Spark builds the plan first (lazy), optimizes it (Catalyst), executes in stages (narrow + wide), and runs tasks on executors.*

  ---

  ## 🚀 Tuning Quickfire

  | Parameter                           | Purpose                                  | Typical Range      |
  | ----------------------------------- | ---------------------------------------- | ------------------ |
  | spark.sql.shuffle.partitions      | Number of partitions post-shuffle        | 400–2000           |
  | spark.sql.files.maxPartitionBytes | Max data size per input partition        | 128MB–512MB        |
  | spark.memory.fraction             | Memory reserved for execution vs caching | Default 0.6        |
  | spark.executor.instances          | Number of executors                      | Depends on cluster |
  | spark.executor.cores              | Cores per executor                       | 4–8                |
  | spark.executor.memory             | Memory per executor                      | 8–32 GB            |
  | spark.driver.memory               | Memory for driver                        | 8–16 GB            |
  | spark.dynamicAllocation.enabled   | Enable/disable autoscaling               | True               |




