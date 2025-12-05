# spark_job.py - Sample PySpark job for big data pipeline

from pyspark.sql import SparkSession

def main():
    spark = SparkSession.builder \
        .appName("SampleBigDataJob") \
        .getOrCreate()

    # Read example CSV file
    df = spark.read.csv("../data/sample.csv", header=True, inferSchema=True)
    df.printSchema()

    # Example transformation
    result = df.groupBy("category").count()
    result.show()

    spark.stop()

if __name__ == "__main__":
    main()
