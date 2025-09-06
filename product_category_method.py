from pyspark.sql import DataFrame

def get_product_category_pairs(products_df, categories_df, product_category_df):
    joined_df = product_category_df \
        .join(products_df, on="product_id", how="inner") \
        .join(categories_df, on="category_id", how="inner") \
        .select("product_name", "category_name")
    
    products_without_categories_df = products_df \
        .join(product_category_df, on="product_id", how="left_anti") \
        .select("product_name")
    
    return joined_df, products_without_categories_df