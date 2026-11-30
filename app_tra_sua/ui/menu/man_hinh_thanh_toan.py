import tkinter as tk
def hien_thi_thanh_toan (man_hinh_nen:tk.Frame):
    man_hinh_thanh_toan = tk.Frame(man_hinh_nen , bg ="#FFCC00")
    man_hinh_thanh_toan.place(relx=2/3,rely=0,relwidth=1/3,relheight=1)
    return man_hinh_thanh_toan