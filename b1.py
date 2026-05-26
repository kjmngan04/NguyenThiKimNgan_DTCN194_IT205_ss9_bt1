#4. Yêu cầu
#Với vai trò kỹ sư phần mềm của Rikkei Education, hãy thực hiện:

#(1) Phân tích lỗi
#Hãy trả lời các câu hỏi sau:

#1 Sau khi chạy dòng lệnh dưới đây, danh sách delivery_orders thay đổi như thế nào?
#delivery_orders.insert(0, "GE000")
# toàn bộ phần tử bị dịch sang phải

#2 Vì sao dòng sau sửa sai đơn hàng cần cập nhật?
#delivery_orders[1] = "GE002-UPDATED"
# sai phần index không phải 1 mà là 2

# Sau khi chèn "GE000" vào đầu danh sách, "GE002" đang nằm ở index nào?
# index = 2

#Vì sao dòng sau gây lỗi?
#delivery_orders.remove(3)
#remove() xóa phần tử theo giá trị , không phải theo vị trí 

#Phương thức remove() xóa phần tử theo giá trị hay theo vị trí?
#giá trị

#Muốn xóa đơn hàng "GE003-CANCEL", cần viết lệnh như thế nào?
# delivery_orders.remove("GE003-CANCEL")

#Phương thức pop() có tác dụng gì?
#xóa phần tử cuối cùng khỏi danh sách và trả về phần tử đó

#Vì sao chương trình báo lỗi khi in biến transferred_order?
# vì biến không tồn tại

#Muốn lưu lại đơn hàng vừa lấy ra bằng pop(), cần viết lệnh như thế nào?
#transferred_order = delivery_orders.pop()
 

#(2) Sửa lỗi

# Danh sách đơn hàng ban đầu
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
delivery_orders.append("GE004")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
delivery_orders.insert(0, "GE000")

# Sửa mã đơn hàng GE002 thành GE002-UPDATED
delivery_orders[2] = "GE002-UPDATED"   

# Xóa đơn hàng bị khách hủy 
delivery_orders.remove("GE003-CANCEL")  

# Lấy đơn hàng cuối cùng ra để bàn giao cho tài xế khác
transferred_order = delivery_orders.pop()  

print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)