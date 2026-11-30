import tkinter as tk
from ui import chinh_sua_man_hinh_chinh, hien_thi_do_uong , hien_thi_nen
from models import DoUong
man_hinh_chinh = tk.Tk() 

#TODO: call màn hình chính
chinh_sua_man_hinh_chinh(man_hinh_chinh)

#TODO: call màn hình nền 
hien_thi_nen(man_hinh_chinh)
#TODO: Hiển thị menu

# products = [DoUong("Hồng trà sữa","L",25000), DoUong("Hồng trà sữa","Xl",35000), DoUong("Hồng trà sữa","M",15000)]
# hien_thi_do_uong(man_hinh_chinh,products)


man_hinh_chinh.mainloop()
