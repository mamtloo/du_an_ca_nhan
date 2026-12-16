#TODO:tên biến bị trùng tên file gây lỗi
#nếu không có Db path sql sẽ tạo file rỗng 
#khi dùng file init sẽ thăng cấp cho các file con từ đó có thể import cùng cấp 
#1.lỗi gặp phải: hệ thống import hien_thi_trang_do_uong 
#mà khi ta gọi from logic import xoa_trang_menu ta chưa thăng cấp cho xoa_trang_menu lên cùng cấp logic
#nếu bị lỗi ta dùng lệnh gọi trực tiếp
#tạo dict để lưu trữ chung
#%P là để check ô entry sau khi đổi giá trị

#phần còn vướng mắc
#1.chưa phân loại được sản phẩm
#2. chưa làm sáng các nút
#3.ô ghi giá trị có thể ghi chữ
#4.chưa hiển thị nút thanh toán
#5.chức năng xóa
#6 cần làm thêm 1 vài màn hình bổ sung
