price = int(input("Nhập đơn giá"))

quantity = int(input("NHập số lượng"))

sum = price * quantity
print(f"Tổng tiền hóa đơn ban đầu là:{sum}")
if(sum >= 1000000):
    sale = sum * 0.1
    print(f"Số tiền được giảm giá là: {sale}")
else:
    sale = 0
price_last = sum - sale
print(f"Số tiền cuối cùng khách phải thanh toán là: {price_last}")