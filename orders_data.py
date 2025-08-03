'''
Chuẩn bị "orders_data.parquet"để có thể sử dụng nó để xây dựng mô hình dự báo.

Làm sạch tập dữ liệu đơn hàng theo yêu cầu được chỉ định trong Sổ làm việc.
Lưu tệp đã cập nhật dưới dạng orders_data_clean.parquet.
'''

from pyspark.sql import (
    SparkSession,
    types,
    functions as F,
)

# Initiate a Spark session
spark = (
    SparkSession
    .builder
    .appName('cleaning_orders_dataset_with_pyspark')
    .getOrCreate()
)

# IMPORT DATA

# Đọc dữ liệu
orders_data = spark.read.parquet('orders_data.parquet')

# Làm sạch và chuẩn bị dữ liệu

orders_data = (
    orders_data
    # Tạo cột mới time_of_day
    .withColumn(
        'time_of_day',
        # When/otherwise (similar to case/when/else) statements extracting hour from timestamp
        F.when((F.hour('order_date') >= 0) & (F.hour('order_date') <= 5), 'night')
         .when((F.hour('order_date') >= 6) & (F.hour('order_date') <= 11), 'morning')
         .when((F.hour('order_date') >= 12) & (F.hour('order_date') <= 17), 'afternoon')
         .when((F.hour('order_date') >= 18) & (F.hour('order_date') <= 23), 'evening')
        # You can keep the otherwise statement as None to validate whether the conditions are exhaustive
         .otherwise(None)
    )
    # Lọc các hàng hóa không phải là "night"
    .filter(
        F.col('time_of_day') != 'night'
    )
    # Chuyển đổi cột order_date sang kiểu dữ liệu DateType
    .withColumn(
        'order_date',
        F.col('order_date').cast(types.DateType())
    )
)


orders_data = (
    orders_data
    # Chuyển đổi cột product và category sang chữ thường
    # Sử dụng lower() để chuyển đổi chữ hoa thành chữ thường
    .withColumn(
        'product',
        F.lower('product')
    )
    .withColumn(
        'category',
        F.lower('category')
    )
    # Lọc các sản phẩm không chứa từ "tv" trong tên sản phẩm
    .filter(
        ~F.col('product').contains('tv')
    )
)


orders_data = (
    orders_data
    # First you split the purchase address by space (" ")
    .withColumn(
        'address_split',
        F.split('purchase_address', ' ')
    )
    # If you look at the address lines, you can see that the state abbreviation is always at the 2nd last position
    .withColumn(
        'purchase_state',
        F.col('address_split').getItem(F.size('address_split') - 2)
    )
    # Dropping address_split columns as it is a temporary technical column
    .drop('address_split')
)

# Tính toán số lượng các bang khác nhau trong cột purchase_state
n_states = (
    orders_data
    .select('purchase_state')
    .distinct()
    .count()
)


# Tính toán số lượng sản phẩm bán được trong tuần 39 của năm 2011

# Lưu trữ dữ liệu đã làm sạch vào file Parquet
(
    orders_data
    .write
    .parquet(
        'orders_data_clean.parquet',
        mode='overwrite',
    )
)