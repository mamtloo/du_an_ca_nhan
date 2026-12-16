import tkinter as tk
from .check_data_logic import check_so
def tang_giam_so_luong_mon(so_luong:tk.StringVar,buoc:int):
    if int(so_luong.get()) + buoc >99:
        so_luong.set("99")
    elif int(so_luong.get()) + buoc <1:
        so_luong.set("1")
    else:
        so_luong.set(str(int(so_luong.get()) + buoc))     
    
