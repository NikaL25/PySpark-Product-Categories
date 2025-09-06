import sys
import os
from pyspark.sql import SparkSession
from product_category_method import get_product_category_pairs



os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

os.environ["JAVA_HOME"] = r"C:\Program Files\Java\jdk-17"
os.environ["PATH"] = os.environ["JAVA_HOME"] + r"\bin;" + os.environ["PATH"]


def main():
    spark = SparkSession.builder \
        .appName("ProductCategoryExample") \
        .master("local[*]") \
        .getOrCreate()

    products_df = spark.createDataFrame([
        (1, "Milk"),
        (2, "Bread"),
        (3, "Apples"),
        (4, "Tea")
    ], ["product_id", "product_name"])

    categories_df = spark.createDataFrame([
       (1, "Dairy"),        
       (2, "Bakery"),       
       (3, "Fruits")    
    ], ["category_id", "category_name"])

    product_category_df = spark.createDataFrame([
        (1, 1),  
        (2, 2),  
        (3, 3),  
        (3, 2)   
    ], ["product_id", "category_id"])

    product_category_pairs_df, products_without_categories_df = get_product_category_pairs(
        products_df, categories_df, product_category_df
    )

    print("📦 Пары 'Product - Category pairs':")
    product_category_pairs_df.show(truncate=False)

    print("🚫 Products without category:")
    products_without_categories_df.show(truncate=False)

    spark.stop()

if __name__ == "__main__":
    main()
