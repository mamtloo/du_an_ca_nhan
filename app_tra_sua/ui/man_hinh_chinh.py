import tkinter as tk
import customtkinter as ctk
from ui.man_hinh_bo_sung.man_hinh_tuy_chon import hien_thi_man_hinh_tuy_chon
from ui.man_hinh_bo_sung.man_hinh_tuy_chon import hien_thi_size_button
def chinh_sua_man_hinh_chinh(man_hinh_chinh:ctk.CTkFrame):
    man_hinh_chinh.title("Quán Trà Sữa Của Vũ")
    chieu_rong_man_hinh = man_hinh_chinh.winfo_screenwidth()
    chieu_cao_man_hinh = man_hinh_chinh.winfo_screenheight()
    man_hinh_chinh.geometry(f"{chieu_rong_man_hinh}x{chieu_cao_man_hinh}")
    man_hinh_chinh.state("zoomed")
    man_hinh_chinh.minsize(width=chieu_rong_man_hinh,height=chieu_cao_man_hinh)
    man_hinh_chinh.resizable(False,False)
    return man_hinh_chinh