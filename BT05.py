total_revenue = 0
total_bill = 0
big_bill = 0

while True:
    total_bill += 1

    bill_value = int(input(f"Khách hàng {total_bill} - Nhập giá trị hóa đơn: "))

    total_revenue += bill_value

    if bill_value >= 1000000:
        big_bill += 1

    choice = input("Có muốn nhập tiếp không? (C/K): ")

    if choice == "K":
        break

if total_bill > 0:
    percent = (big_bill / total_bill) * 100
else:
    percent = 0

print("\n--- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ---")
print(f"Tổng số hóa đơn đã xử lý: {total_bill} hóa đơn.")
print(f"Tổng doanh thu ngày hôm nay: {total_revenue:,} VND.")
print(f"Số hóa đơn lớn (>= 1,000,000 VND): {big_bill} hóa đơn.")
print(f"Tỷ lệ hóa đơn lớn đạt: {percent:.1f}% trên tổng số đơn hàng.")