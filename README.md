Là một Kỹ sư Dữ liệu tại công ty thương mại điện tử thiết bị điện tử Voltmart, bạn đã được một nhóm Máy học yêu cầu làm sạch dữ liệu chứa thông tin về các đơn hàng được đặt trong năm ngoái. Họ đang có kế hoạch sử dụng dữ liệu đã được làm sạch này để xây dựng mô hình dự báo nhu cầu. Để thực hiện điều này, họ đã chia sẻ các yêu cầu liên quan đến định dạng bảng đầu ra mong muốn.

Một nhà phân tích đã chia sẻ một tệp parquet có tên `"orders_data.parquet"` để bạn xử lý làm sạch và tiền xử lý.

Bạn có thể xem lược đồ (schema) của tập dữ liệu dưới đây cùng với **yêu cầu làm sạch**:

## `orders_data.parquet`

| Cột               | Kiểu dữ liệu | Mô tả                                                          | Yêu cầu làm sạch                                                                                              |
|-------------------|--------------|----------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|
| `order_date`      | `timestamp`  | Ngày và giờ khi đơn hàng được đặt                              | *Chỉnh sửa:* Loại bỏ các đơn hàng được đặt từ 0h đến 5h sáng (bao gồm); chuyển từ timestamp sang date        |
| `time_of_day`     | `string`     | Thời điểm trong ngày khi đơn hàng được đặt                     | *Cột mới:* (giới hạn dưới bao gồm, giới hạn trên không bao gồm): "morning" từ 5–12h, "afternoon" từ 12–18h, "evening" từ 18–24h |
| `order_id`        | `long`       | Mã đơn hàng                                                    | *Không có yêu cầu*                                                                                             |
| `product`         | `string`     | Tên sản phẩm được đặt mua                                      | Loại bỏ các hàng chứa "TV"; chuyển tất cả giá trị thành chữ thường (lowercase)                               |
| `product_ean`     | `double`     | Mã định danh sản phẩm                                          | *Không có yêu cầu*                                                                                             |
| `category`        | `string`     | Danh mục rộng hơn của sản phẩm                                 | Chuyển tất cả giá trị thành chữ thường (lowercase)                                                            |
| `purchase_address`| `string`     | Địa chỉ nơi đơn hàng được đặt ("Tên đường, Thành phố, Bang ZIP")| *Không có yêu cầu*                                                                                             |
| `purchase_state`  | `string`     | Bang (thuộc Mỹ) nơi đơn hàng được đặt                          | *Cột mới:* Chứa tên bang được trích xuất từ địa chỉ mua hàng                                                  |
| `quantity_ordered`| `long`       | Số lượng đơn vị sản phẩm được đặt                              | *Không có yêu cầu*                                                                                             |
| `price_each`      | `double`     | Giá mỗi đơn vị sản phẩm                                        | *Không có yêu cầu*                                                                                             |
| `cost_price`      | `double`     | Chi phí sản xuất cho mỗi đơn vị sản phẩm                       | *Không có yêu cầu*                                                                                             |
| `turnover`        | `double`     | Tổng số tiền đã trả cho sản phẩm (số lượng x giá)              | *Không có yêu cầu*                                                                                             |
| `margin`          | `double`     | Lợi nhuận từ việc bán sản phẩm (doanh thu - chi phí)          | *Không có yêu cầu*                                                                                             |
