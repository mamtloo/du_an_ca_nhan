import tkinter as tk
from .menu import hien_thi_menu 
from .menu import hien_thi_thanh_toan
def hien_thi_nen(man_hinh_chinh:tk.Frame):
    man_hinh_nen = tk.Frame(man_hinh_chinh,bg = "#808080",)
    man_hinh_nen.pack(fill = "both",expand = True)
    man_hinh_nen.rowconfigure(0,weight=1,uniform="hang")
    man_hinh_nen.columnconfigure(0,weight=7,uniform="cot")
    man_hinh_nen.columnconfigure(1,weight=3,uniform="cot")
    hien_thi_menu(man_hinh_nen)
    hien_thi_thanh_toan(man_hinh_nen)