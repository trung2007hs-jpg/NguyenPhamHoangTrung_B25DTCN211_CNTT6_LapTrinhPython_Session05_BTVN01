# Lỗi:
#    - Duyệt Tháng trước, Chi nhánh sau.
#    - Báo cáo bị xé lẻ theo tháng, không gom cụm theo từng chi nhánh.
#    - Biến 'revenue' bị ghi đè, sai lệch dữ liệu khi in.

# sửa:
#    - Duyệt Chi nhánh trước, Tháng sau.
#    - Gom đúng luồng dữ liệu của từng chi nhánh theo chuẩn nghiệp vụ.
#    - Nhập đến đâu in đến đó để tránh lỗi ghi đè biến.

branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3
for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        revenue = int(
            input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: ")
        )
for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        print(f"Chi nhánh {branch}, tháng {month}: {revenue} triệu đồng")