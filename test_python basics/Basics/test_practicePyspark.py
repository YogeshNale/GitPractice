import pytest as py
from pyspark.sql import SparkSession
spark=SparkSession.builder.appName("Practice pyspark").getOrCreate()
spark.sparkContext.setLogLevel("WARN")
from pyspark.sql import functions as F


class TestsparkPratice:

    @py.mark.sanity
    def test_sparkPractic(self):

        df=spark.read.csv("test_python basics\Basics\Sales.csv",inferSchema=True)
        df.show()
        df.printSchema()

    @py.mark.reg
    def test_withOption(self):
        df=spark.read.option("header","True").option("inferschema","True").csv("test_python basics\Basics\Sales.csv")
        df=df.orderBy('Quantity',ascending=True)
        df=df.filter((df.Unit_Price>50000) & (df.Sales>100000))
        df=df.groupBy('Region').agg(F.sum('Unit_Price').alias('Total Unit Price'),F.max('Sales').alias('Max_Sales'))
        df=df.filter(df.Max_Sales>180000)
        df.show()


        
        