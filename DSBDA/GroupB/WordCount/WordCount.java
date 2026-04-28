// ============================================================
// HADOOP WORDCOUNT – COMPLETE UBUNTU STEPS
// (Combined & Refined Reference)
// ============================================================
//
// FLOW OVERVIEW:
//   Check Install → Start Services → Write Java Files →
//   Compile → JAR → HDFS Setup → Run Job → View Output
//
// ============================================================


// ============================================================
// PRE-STEP: Verify Java & Hadoop Installation
// ============================================================
//
// java -version
// hadoop version


// ============================================================
// STEP 1: Start Hadoop Services
// ============================================================
//
// Start all Hadoop daemons (NameNode, DataNode, SecondaryNameNode):
// start-dfs.sh
//
// Verify all services are running:
// jps
//
// Expected output:
//   NameNode
//   DataNode
//   SecondaryNameNode
//   Jps
//
// ⚠️  If DataNode is MISSING → See "DATANODE FIX" section at bottom


// ============================================================
// STEP 2: Create Working Directory (Local)
// ============================================================
//
// mkdir wordcount_class
// cd wordcount_class


// ============================================================
// STEP 3: Create Java Source File
// ============================================================
// ONE file contains everything as static inner classes:
//   WordCount.java → holds WordMapper + WordReducer + main()
//
// STRUCTURE CONCEPT:
//   Mapper  → reads each line → tokenizes → emits (word, 1)
//   Reducer → receives all (word, [1,1,1...]) → sums → emits (word, total)
//   main()  → configures job, sets paths, submits to cluster
//
// gedit WordCount.java
//
// -------------------------------------------------------
// FILE: WordCount.java  (Single file — all 3 parts inside)
// -------------------------------------------------------
//
// import java.io.IOException;
// import java.util.StringTokenizer;
//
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
// public class WordCount {
//
//     // ── MAPPER ──────────────────────────────────────────────
//     // Input : (Object key, Text value)   → one line of text
//     // Output: (Text word, IntWritable 1) → one pair per word
//
//     public static class WordMapper
//             extends Mapper<Object, Text, Text, IntWritable> {
//
//         private final static IntWritable one = new IntWritable(1);
//         private Text word = new Text();
//
//         public void map(Object key, Text value, Context context)
//                 throws IOException, InterruptedException {
//
//             StringTokenizer itr = new StringTokenizer(value.toString());
//             while (itr.hasMoreTokens()) {
//                 word.set(itr.nextToken());       // get next word
//                 context.write(word, one);        // emit (word, 1)
//             }
//         }
//     }
//
//     // ── REDUCER ─────────────────────────────────────────────
//     // Input : (Text word, Iterable<IntWritable> [1,1,1...])
//     // Output: (Text word, IntWritable totalCount)
//
//     public static class WordReducer
//             extends Reducer<Text, IntWritable, Text, IntWritable> {
//
//         public void reduce(Text key, Iterable<IntWritable> values, Context context)
//                 throws IOException, InterruptedException {
//
//             int sum = 0;
//             for (IntWritable val : values) {
//                 sum += val.get();                // add each 1
//             }
//             context.write(key, new IntWritable(sum));  // emit (word, total)
//         }
//     }
//
//     // ── DRIVER (main) ────────────────────────────────────────
//     // Configures the job: sets Mapper, Reducer, input/output paths
//
//     public static void main(String[] args) throws Exception {
//
//         Configuration conf = new Configuration();
//         Job job = Job.getInstance(conf, "Word Count");
//
//         job.setJarByClass(WordCount.class);       // main class
//         job.setMapperClass(WordMapper.class);     // which Mapper
//         job.setReducerClass(WordReducer.class);   // which Reducer
//
//         job.setOutputKeyClass(Text.class);        // output key type
//         job.setOutputValueClass(IntWritable.class); // output value type
//
//         FileInputFormat.addInputPath(job, new Path(args[0]));   // HDFS input
//         FileOutputFormat.setOutputPath(job, new Path(args[1])); // HDFS output
//
//         System.exit(job.waitForCompletion(true) ? 0 : 1);
//     }
// }


// ============================================================
// STEP 4: Create Input Text File (Local)
// ============================================================
//
// gedit UN.txt
//   (or)
// nano UN.txt
//
// Example content to type:
//   hadoop hello world hello
//   hadoop is a framework
//   hello hadoop
//
// Save and exit.


// ============================================================
// STEP 5: (IMPORTANT) Remove Old HDFS Directories if They Exist
// ============================================================
// Hadoop will NOT overwrite existing output — always clean first.
//
// hdfs dfs -rm -r /word_count
// hdfs dfs -rm -r /word_count_output


// ============================================================
// STEP 6: Create HDFS Input Directory and Upload File
// ============================================================
//
// hdfs dfs -mkdir /word_count
// hdfs dfs -put UN.txt /word_count/
//
// Verify upload:
// hdfs dfs -ls /word_count


// ============================================================
// STEP 7: Compile All Java Files Using Hadoop Classpath
// ============================================================
//
// javac -cp $(hadoop classpath) WordCount.java
//
// Compiles WordCount.java → produces:
//   WordCount.class
//   WordCount$WordMapper.class
//   WordCount$WordReducer.class
// (Inner classes get their own .class files automatically)


// ============================================================
// STEP 8: Package Compiled Classes into a JAR File
// ============================================================
//
// jar -cvf wordcount.jar *.class
//
// Flags:
//   c = create new archive
//   v = verbose output
//   f = specify filename


// ============================================================
// STEP 9: Run the WordCount MapReduce Job
// ============================================================
//
// hadoop jar wordcount.jar WordCount \
//     /word_count/UN.txt \
//     /word_count_output
//
// Format:
//   hadoop jar <jar-file>  <MainClass>  <input-path>  <output-path>


// ============================================================
// STEP 10: Verify and View Output
// ============================================================
//
// Check output files created:
// hdfs dfs -ls /word_count_output
//
// You will see:
//   _SUCCESS          ← job completed successfully
//   part-r-00000      ← actual word count results
//
// View the result:
// hdfs dfs -cat /word_count_output/part-r-00000
//
// Example output:
//   framework    1
//   hadoop       3
//   hello        3
//   is           1
//   world        1


// ============================================================
// ⚠️  DATANODE FIX — If DataNode is NOT Running After jps
// ============================================================
//
// SYMPTOM: jps shows NameNode + SecondaryNameNode but NO DataNode
//
// WHY IT HAPPENS:
//   ❌ NameNode format mismatch (cluster ID changed)
//   ❌ Old stale Hadoop data in namenode/datanode folders
//   ❌ Permission issues on Hadoop data directories
//   ❌ Port conflict or corrupted /tmp storage


// ------ FIX STEP 1: Check Logs --------------------------------
// cd $HADOOP_HOME/logs
// cat hadoop-*-datanode-*.log
//
// Look for errors like:
//   "Incompatible cluster ID"
//   "Directory not found"
//   "Permission denied"


// ------ FIX STEP 2: Stop Hadoop --------------------------------
// stop-dfs.sh


// ------ FIX STEP 3: Delete Old NameNode and DataNode Data ------
// ⚠️  WARNING — This deletes all HDFS data. Only do when needed.
//
// rm -rf /usr/local/hadoop/data/namenode/*
// rm -rf /usr/local/hadoop/data/datanode/*
//
// (Use paths configured in your hdfs-site.xml)


// ------ FIX STEP 4: Reformat NameNode --------------------------
// hdfs namenode -format


// ------ FIX STEP 5: Restart Hadoop -----------------------------
// start-dfs.sh


// ------ FIX STEP 6: Verify DataNode is Now Running -------------
// jps
//
// Expected:
//   NameNode
//   DataNode        ✔
//   SecondaryNameNode


// ------ FIX STEP 7: If DataNode Still Missing (Manual Start) ---
// hdfs --daemon start datanode
// jps


// ------ FIX STEP 8: Check Disk Space and Permissions ----------
// df -h
// sudo chown -R $USER:$USER /usr/local/hadoop


// ------ FIX STEP 9: Verify HDFS is Healthy --------------------
// hdfs dfs -ls /
// (If this works → cluster is healthy → proceed with job)


// ============================================================
// QUICK REVISION SUMMARY (For Exam/Viva)
// ============================================================
//
// FULL FLOW (9 commands to memorize):
//   1.  start-dfs.sh
//   2.  jps
//   3.  hdfs dfs -rm -r /word_count_output
//   4.  hdfs dfs -mkdir /word_count
//   5.  hdfs dfs -put UN.txt /word_count/
//   6.  javac -cp $(hadoop classpath) WordCount.java
//   7.  jar -cvf wordcount.jar *.class
//   8.  hadoop jar wordcount.jar WordCount /word_count/UN.txt /word_count_output
//   9.  hdfs dfs -cat /word_count_output/part-r-00000
//
// 1 JAVA FILE — WordCount.java — 3 inner parts:
//   WordMapper  (static inner class) → extends Mapper   → map()    → emits (word, 1)
//   WordReducer (static inner class) → extends Reducer  → reduce() → emits (word, total)
//   main()                           → Driver            → sets Mapper, Reducer, paths
//
// KEY TYPES (for viva):
//   Mapper<Object, Text, Text, IntWritable>
//   Reducer<Text, IntWritable, Text, IntWritable>
//   StringTokenizer  → splits each line into words
//   IntWritable      → Hadoop int wrapper
//   Text             → Hadoop string wrapper
//   context.write()  → emits output
//
// COMPILE produces 3 .class files from 1 .java:
//   WordCount.class
//   WordCount$WordMapper.class
//   WordCount$WordReducer.class
//
// DATANODE FIX (Short):
//   stop-dfs.sh → rm old data → hdfs namenode -format → start-dfs.sh → jps