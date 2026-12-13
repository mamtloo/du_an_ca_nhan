import tkinter as tk
import customtkinter as ctk
from ui import chinh_sua_man_hinh_chinh , hien_thi_nen 
# from ui.man_hinh_bo_sung.man_hinh_tuy_chon import hien_thi_man_hinh_tuy_chon
# from ui.man_hinh_bo_sung.man_hinh_tuy_chon import hien_thi_size_button
man_hinh_chinh = ctk.CTk()

#TODO: call màn hình chính
chinh_sua_man_hinh_chinh(man_hinh_chinh)

#TODO: call màn hình nền 
hien_thi_nen(man_hinh_chinh)

man_hinh_chinh.mainloop()
