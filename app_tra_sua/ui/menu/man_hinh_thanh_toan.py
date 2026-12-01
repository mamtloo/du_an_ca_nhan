import tkinter as tk
def hien_thi_thanh_toan (man_hinh_nen:tk.Frame):
    man_hinh_thanh_toan = tk.Frame(man_hinh_nen , bg ="#FFCC00")
    # man_hinh_thanh_toan.place(relx=2/3,rely=0,relwidth=1/3,relheight=1)
    man_hinh_thanh_toan.rowconfigure(0,weight=1,uniform="hang")
    man_hinh_thanh_toan.rowconfigure(1,weight=7,uniform="hang")
    man_hinh_thanh_toan.rowconfigure(2,weight=1,uniform="hang")
    man_hinh_thanh_toan.rowconfigure(1,weight=7,uniform="hang")
    man_hinh_thanh_toan.columnconfigure(0,weight=1,uniform="cot")
    man_hinh_thanh_toan.grid(row=0,column=1,sticky="nsew")
    return man_hinh_thanh_toan