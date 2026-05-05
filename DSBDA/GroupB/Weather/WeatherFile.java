// ============================================================
// HADOOP WEATHER DATA – AVERAGE TEMPERATURE, DEW POINT & WIND SPEED
// (Complete Ubuntu Steps – MapReduce Reference)
// ============================================================
//
// FLOW OVERVIEW:
//   Check Install → Start Services → Write Java File →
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
// mkdir weather_avg
// cd weather_avg


// ============================================================
// STEP 3: Create Input Text File (Local)
// ============================================================
//
// gedit sample_weather.txt
//   (or)
// nano sample_weather.txt
//
// FILE FORMAT (tab or space separated):
//   Date        Temperature(°F)   DewPoint(°F)   WindSpeed(mph)
//
// Example content to type:
//   2024-01-01  72.5  65.3  12.4
//   2024-01-02  68.0  60.1  15.2
//   2024-01-03  75.3  70.2  10.8
//   2024-01-04  80.1  74.5   8.6
//   2024-01-05  65.4  58.9  20.1
//
// Save and exit.
//
// ⚠️  IMPORTANT: Each line has exactly 4 fields separated by spaces.
//      Col 0 = Date (skipped by mapper)
//      Col 1 = Temperature
//      Col 2 = Dew Point
//      Col 3 = Wind Speed


// ============================================================
// STEP 4: Create Java Source File
// ============================================================
// ONE file contains everything as static inner classes:
//   WeatherAverage.java → holds WeatherMapper + WeatherReducer + main()
//
// STRUCTURE CONCEPT:
//   Mapper  → reads each line → parses fields → emits (field_name, value)
//   Reducer → receives all (field_name, [v1, v2, v3...]) → averages → emits (field_name, avg)
//   main()  → configures job, sets paths, submits to cluster
//
// gedit WeatherAverage.java
//
// -------------------------------------------------------
// FILE: WeatherAverage.java  (Single file — all 3 parts inside)
// -------------------------------------------------------
//
// import java.io.IOException;
//
// import org.apache.hadoop.conf.Configuration;
// import org.apache.hadoop.fs.Path;
// import org.apache.hadoop.io.DoubleWritable;
// import org.apache.hadoop.io.Text;
// import org.apache.hadoop.mapreduce.Job;
// import org.apache.hadoop.mapreduce.Mapper;
// import org.apache.hadoop.mapreduce.Reducer;
// import org.apache.hadoop.mapreduce.lib.input.FileInputFormat;
// import org.apache.hadoop.mapreduce.lib.output.FileOutputFormat;
//
// public class WeatherAverage {
//
//     // ── MAPPER ──────────────────────────────────────────────
//     // Input : (Object key, Text value) → one line of weather data
//     // Output: (Text fieldName, DoubleWritable value)
//     //         Emits 3 pairs per line:
//     //           ("TEMPERATURE", 72.5)
//     //           ("DEWPOINT",    65.3)
//     //           ("WINDSPEED",   12.4)
//
//     public static class WeatherMapper
//             extends Mapper<Object, Text, Text, DoubleWritable> {
//
//         public void map(Object key, Text value, Context context)
//                 throws IOException, InterruptedException {
//
//             String line = value.toString().trim();
//
//             // Skip empty lines or header lines (if any)
//             if (line.isEmpty() || line.startsWith("#") || line.startsWith("Date")) {
//                 return;
//             }
//
//             // Split by one or more whitespace characters
//             String[] fields = line.split("\\s+");
//
//             // Expect at least 4 columns: Date, Temp, DewPoint, WindSpeed
//             if (fields.length < 4) return;
//
//             try {
//                 double temperature = Double.parseDouble(fields[1]);
//                 double dewPoint    = Double.parseDouble(fields[2]);
//                 double windSpeed   = Double.parseDouble(fields[3]);
//
//                 context.write(new Text("TEMPERATURE"), new DoubleWritable(temperature));
//                 context.write(new Text("DEWPOINT"),    new DoubleWritable(dewPoint));
//                 context.write(new Text("WINDSPEED"),   new DoubleWritable(windSpeed));
//
//             } catch (NumberFormatException e) {
//                 // Skip lines with non-numeric values
//             }
//         }
//     }
//
//     // ── REDUCER ─────────────────────────────────────────────
//     // Input : (Text fieldName, Iterable<DoubleWritable> [v1, v2, v3...])
//     // Output: (Text fieldName, DoubleWritable average)
//     //
//     // For each key (TEMPERATURE / DEWPOINT / WINDSPEED):
//     //   sum all values, count them, divide → average
//
//     public static class WeatherReducer
//             extends Reducer<Text, DoubleWritable, Text, DoubleWritable> {
//
//         public void reduce(Text key, Iterable<DoubleWritable> values, Context context)
//                 throws IOException, InterruptedException {
//
//             double sum   = 0.0;
//             int    count = 0;
//
//             for (DoubleWritable val : values) {
//                 sum += val.get();   // accumulate all values
//                 count++;            // count number of records
//             }
//
//             double average = (count > 0) ? sum / count : 0.0;
//
//             context.write(key, new DoubleWritable(average));   // emit (fieldName, avg)
//         }
//     }
//
//     // ── DRIVER (main) ────────────────────────────────────────
//     // Configures the job: sets Mapper, Reducer, input/output paths
//
//     public static void main(String[] args) throws Exception {
//
//         Configuration conf = new Configuration();
//         Job job = Job.getInstance(conf, "Weather Average");
//
//         job.setJarByClass(WeatherAverage.class);         // main class
//         job.setMapperClass(WeatherMapper.class);         // which Mapper
//         job.setReducerClass(WeatherReducer.class);       // which Reducer
//
//         job.setOutputKeyClass(Text.class);               // output key   → field name
//         job.setOutputValueClass(DoubleWritable.class);   // output value → average
//
//         FileInputFormat.addInputPath(job, new Path(args[0]));    // HDFS input
//         FileOutputFormat.setOutputPath(job, new Path(args[1]));  // HDFS output
//
//         System.exit(job.waitForCompletion(true) ? 0 : 1);
//     }
// }


// ============================================================
// STEP 5: (IMPORTANT) Remove Old HDFS Directories if They Exist
// ============================================================
// Hadoop will NOT overwrite existing output — always clean first.
//
// hdfs dfs -rm -r /weather_input
// hdfs dfs -rm -r /weather_output


// ============================================================
// STEP 6: Create HDFS Input Directory and Upload File
// ============================================================
//
// hdfs dfs -mkdir /weather_input
// hdfs dfs -put sample_weather.txt /weather_input/
//
// Verify upload:
// hdfs dfs -ls /weather_input


// ============================================================
// STEP 7: Compile All Java Files Using Hadoop Classpath
// ============================================================
//
// javac -cp $(hadoop classpath) WeatherAverage.java
//
// Compiles WeatherAverage.java → produces:
//   WeatherAverage.class
//   WeatherAverage$WeatherMapper.class
//   WeatherAverage$WeatherReducer.class
// (Inner classes get their own .class files automatically)


// ============================================================
// STEP 8: Package Compiled Classes into a JAR File
// ============================================================
//
// jar -cvf weatheravg.jar *.class
//
// Flags:
//   c = create new archive
//   v = verbose output
//   f = specify filename


// ============================================================
// STEP 9: Run the WeatherAverage MapReduce Job
// ============================================================
//
// hadoop jar weatheravg.jar WeatherAverage \
//     /weather_input/sample_weather.txt \
//     /weather_output
//
// Format:
//   hadoop jar <jar-file>  <MainClass>  <input-path>  <output-path>


// ============================================================
// STEP 10: Verify and View Output
// ============================================================
//
// Check output files created:
// hdfs dfs -ls /weather_output
//
// You will see:
//   _SUCCESS          ← job completed successfully
//   part-r-00000      ← actual average results
//
// View the result:
// hdfs dfs -cat /weather_output/part-r-00000
//
// Example output (for the 5 sample lines above):
//   DEWPOINT       65.8
//   TEMPERATURE    72.26
//   WINDSPEED      13.42
//
// ✔ Output is sorted alphabetically by key (Hadoop default behavior)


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
//   3.  hdfs dfs -rm -r /weather_output
//   4.  hdfs dfs -mkdir /weather_input
//   5.  hdfs dfs -put sample_weather.txt /weather_input/
//   6.  javac -cp $(hadoop classpath) WeatherAverage.java
//   7.  jar -cvf weatheravg.jar *.class
//   8.  hadoop jar weatheravg.jar WeatherAverage /weather_input/sample_weather.txt /weather_output
//   9.  hdfs dfs -cat /weather_output/part-r-00000
//
// 1 JAVA FILE — WeatherAverage.java — 3 inner parts:
//   WeatherMapper  (static inner class) → extends Mapper   → map()    → emits (field, value)
//   WeatherReducer (static inner class) → extends Reducer  → reduce() → emits (field, avg)
//   main()                              → Driver            → sets Mapper, Reducer, paths
//
// KEY TYPES (for viva):
//   Mapper<Object, Text, Text, DoubleWritable>
//   Reducer<Text, DoubleWritable, Text, DoubleWritable>
//   Double.parseDouble()  → converts String field to double
//   line.split("\\s+")   → splits line on any whitespace
//   DoubleWritable        → Hadoop double wrapper (like IntWritable for decimals)
//   Text                  → Hadoop string wrapper
//   context.write()       → emits output
//
// MAPPER LOGIC (3 emits per line):
//   fields[0] = Date        → IGNORED
//   fields[1] = Temperature → emit ("TEMPERATURE", value)
//   fields[2] = Dew Point   → emit ("DEWPOINT",    value)
//   fields[3] = Wind Speed  → emit ("WINDSPEED",   value)
//
// REDUCER LOGIC (average formula):
//   sum = sum of all values for that key
//   count = number of records
//   average = sum / count
//   emit (key, average)
//
// COMPILE produces 3 .class files from 1 .java:
//   WeatherAverage.class
//   WeatherAverage$WeatherMapper.class
//   WeatherAverage$WeatherReducer.class
//
// WHY DoubleWritable INSTEAD OF IntWritable?
//   Temperature, DewPoint, WindSpeed are decimal values → need double precision
//   IntWritable only holds whole numbers → would lose decimals
//   DoubleWritable is Hadoop's serializable wrapper for Java double
//
// DATANODE FIX (Short):
//   stop-dfs.sh → rm old data → hdfs namenode -format → start-dfs.sh → jps