# Thông tin sản phẩm ban đầu
# tuple product_info co 4 phần tử
product_info = ("SP001", "Áo polo nam", "Size L", 299000)

# Lấy mã sản phẩm
# Mã sản phẩm ở vị trí 0
product_code = product_info[0]

# Lấy tên sản phẩm
# Vị trí tên sản phẩm ở vị trí 1
product_name = product_info[1]

# Đếm số lượng thông tin sản phẩm
# đếm số lượng thì dùng len
product_length = len(product_info)

# Cập nhật giá bán
# vì tuple không được cập nhật trực tiếp
# Chuyển thành list để update rồi chuyển lại thành tuple
my_list = list (product_info)
my_list[3] = 279000
product_info = tuple(my_list)
print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)