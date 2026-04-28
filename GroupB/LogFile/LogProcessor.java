// ============================================================
// HADOOP MAPREDUCE – LOG FILE PROCESSING
// Assumption: Java (JDK), Apache Hadoop, and all required
//             Hadoop services are already installed,
//             configured, and running correctly on Ubuntu.
// Objective:  Execute a MapReduce program that processes a
//             system log file and counts log levels
//             (INFO, WARN, ERROR).
// ============================================================


// ============================================================
// STEP 1: Verify Hadoop Services Are Running
// Why: MapReduce jobs require NameNode and DataNode to be
//      active. If either is missing the job will fail.
// ============================================================

// jps
//
// Expected output:
//   NameNode
//   DataNode
//   SecondaryNameNode
//   Jps


// ============================================================
// STEP 2: Create Working Directory (Local)
// Why: Keeps all project files (Java source, .class, JAR,
//      input) organised in one place.
// ============================================================

// mkdir -p ~/hadoop_logs_mr
// cd ~/hadoop_logs_mr


// ============================================================
// STEP 3: Create the Input Log File (Local)
// Why: This is the file the MapReduce job will process.
//      Log level MUST be the first word on every line —
//      the Mapper extracts it using parts[0].
//
// Log Format:
//   INFO  <space> message    ✅  parts[0] = "INFO"
//   WARN  <space> message    ✅  parts[0] = "WARN"
//   ERROR <space> message    ✅  parts[0] = "ERROR"
//   [2024] INFO message      ❌  parts[0] = "[2024]" ← wrong
// ============================================================

// nano logs.txt
//
// Paste the following sample content:
//   INFO  Server started successfully
//   INFO  User logged in
//   WARN  Disk space running low
//   ERROR Failed to connect to database
//   INFO  Backup completed


// ============================================================
// STEP 4: Create the Java MapReduce Source File
// Why: Single Java file containing all 3 required components —
//      Mapper (extracts log level per line),
//      Reducer (sums counts per log level),
//      Driver  (configures and submits the job to Hadoop).
// ============================================================

// nano LogProcessor.java

// -----------------------------------------------------------
// FILE: LogProcessor.java  (paste this entire block)
// -----------------------------------------------------------
//
// import java.io.IOException;
// import org.apache.hadoop.conf.Configuration;
// import org.apache.hadoop.fs.Path;
// import org.apache.hadoop.io.IntWritable;
// import org.apache.hadoop.io.Text;
// import org.apache.hadoop.mapreduce.Job;
// import org.apache.hadoop.mapreduce.Mapper;
// import org.apache.hadoop.mapreduce.Reducer;
// import org.apache.hadoop.mapreduce.lib.input.FileInputFormat;
// import org.apache.hadoop.mapreduce.lib.output.FileOutputFormat;
//
// public class LogProcessor {
//
//     // ---------- MAPPER ----------
//     // Input : One log line
//     // Output: (LogLevel, 1)
//     public static class LogMapper
//             extends Mapper<Object, Text, Text, IntWritable> {
//
//         private final static IntWritable one = new IntWritable(1);
//         private Text logLevel = new Text();
//
//         public void map(Object key, Text value, Context context)
//                 throws IOException, InterruptedException {
//
//             String line = value.toString();
//             String[] parts = line.split(" ");
//             if (parts.length > 0) {
//                 logLevel.set(parts[0]);        // INFO / WARN / ERROR
//                 context.write(logLevel, one);  // emit (logLevel, 1)
//             }
//         }
//     }
//
//     // ---------- REDUCER ----------
//     // Input : (LogLevel, [1,1,1...])
//     // Output: (LogLevel, totalCount)
//     public static class LogReducer
//             extends Reducer<Text, IntWritable, Text, IntWritable> {
//
//         public void reduce(Text key, Iterable<IntWritable> values, Context context)
//                 throws IOException, InterruptedException {
//
//             int count = 0;
//             for (IntWritable val : values) {
//                 count += val.get();
//             }
//             context.write(key, new IntWritable(count));
//         }
//     }
//
//     // ---------- DRIVER ----------
//     public static void main(String[] args) throws Exception {
//
//         Configuration conf = new Configuration();
//         Job job = Job.getInstance(conf, "Log File Processing");
//
//         job.setJarByClass(LogProcessor.class);
//         job.setMapperClass(LogMapper.class);
//         job.setReducerClass(LogReducer.class);
//
//         job.setOutputKeyClass(Text.class);
//         job.setOutputValueClass(IntWritable.class);
//
//         FileInputFormat.addInputPath(job, new Path(args[0]));
//         FileOutputFormat.setOutputPath(job, new Path(args[1]));
//
//         System.exit(job.waitForCompletion(true) ? 0 : 1);
//     }
// }


// ============================================================
// STEP 5: Remove Old HDFS Directories (If They Exist)
// Why: Hadoop will NOT overwrite an existing output directory.
//      The job will FAIL if /logoutput already exists.
//      Always clean up before every run.
// ============================================================

// hdfs dfs -rm -r /loginput
// hdfs dfs -rm -r /logoutput


// ============================================================
// STEP 6: Create HDFS Input Directory and Upload Log File
// Why: MapReduce reads input from HDFS, not the local file
//      system. The file must be in HDFS before the job runs.
// ============================================================

// hdfs dfs -mkdir -p /loginput
// hdfs dfs -put ~/hadoop_logs_mr/logs.txt /loginput/

// Verify the upload:
// hdfs dfs -ls /loginput


// ============================================================
// STEP 7: Compile the Java Source File
// Why: Converts LogProcessor.java into .class bytecode.
//      $(hadoop classpath) provides all Hadoop library paths
//      so the compiler can resolve Hadoop-specific imports.
//      -d . places all generated .class files in the current
//      directory.
// ============================================================

// javac -classpath $(hadoop classpath) -d . LogProcessor.java
//
// Produces 3 .class files (inner classes use $ notation):
//   LogProcessor.class
//   LogProcessor$LogMapper.class
//   LogProcessor$LogReducer.class


// ============================================================
// STEP 8: Package .class Files into a JAR
// Why: Hadoop requires a JAR to distribute the program across
//      the cluster. LogProcessor*.class captures all 3 inner
//      class files in one command using wildcard.
//
// Flags:
//   c = create new archive
//   f = specify the output filename
// ============================================================

// jar cf LogProcessor.jar LogProcessor*.class


// ============================================================
// STEP 9: Run the MapReduce Job
// Why: Submits the JAR to Hadoop. Hadoop splits the HDFS
//      input, runs the Mapper on each split, shuffles and
//      sorts the intermediate output by key, then runs the
//      Reducer to produce the final count per log level.
//
// Format:
//   hadoop jar <jar-file> <MainClass> <input-path> <output-path>
// ============================================================

// hadoop jar LogProcessor.jar LogProcessor /loginput/logs.txt /logoutput


// ============================================================
// STEP 10: View the Output
// Why: _SUCCESS confirms the job completed without errors.
//      part-r-00000 contains the Reducer's final output —
//      one log level and its count per line.
// ============================================================

// List output files:
// hdfs dfs -ls /logoutput
//
// Files present:
//   _SUCCESS       ← job finished successfully
//   part-r-00000   ← final Reducer output

// Print the result:
// hdfs dfs -cat /logoutput/part-r-00000
//
// Expected Output:
//   ERROR    1
//   INFO     3
//   WARN     1


// ============================================================
// QUICK REVISION SUMMARY (For Exam / Viva)
// ============================================================
//
// 9 COMMANDS IN ORDER:
//   1. jps
//   2. hdfs dfs -rm -r /loginput  /logoutput
//   3. hdfs dfs -mkdir -p /loginput
//   4. hdfs dfs -put ~/hadoop_logs_mr/logs.txt /loginput/
//   5. javac -classpath $(hadoop classpath) -d . LogProcessor.java
//   6. jar cf LogProcessor.jar LogProcessor*.class
//   7. hadoop jar LogProcessor.jar LogProcessor /loginput/logs.txt /logoutput
//   8. hdfs dfs -ls /logoutput
//   9. hdfs dfs -cat /logoutput/part-r-00000
//
// 3 PARTS INSIDE LogProcessor.java:
//   LogMapper  → extends Mapper   → splits line → parts[0] → emits (logLevel, 1)
//   LogReducer → extends Reducer  → sums [1,1,1...] → emits (logLevel, total)
//   main()     → Driver           → sets Mapper, Reducer, input/output paths
//
// KEY TYPES:
//   Mapper<Object, Text, Text, IntWritable>       → (inKey, inVal, outKey, outVal)
//   Reducer<Text, IntWritable, Text, IntWritable> → (inKey, inVal, outKey, outVal)
//   IntWritable  → Hadoop's serializable int wrapper
//   Text         → Hadoop's serializable String wrapper
//   context.write() → emits a (key, value) pair from Mapper or Reducer