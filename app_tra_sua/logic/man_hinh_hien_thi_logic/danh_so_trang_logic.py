import tkinter as tk
def tang_giam_trang(so_trang_label:tk.Label,trang:tk.StringVar,buoc:int,so_trang_toi_da:int):  
    if int(trang.get()) + buoc <1:
        so_trang_label.configure(text=f"1/{so_trang_toi_da}")
        return 1
    if int(trang.get()) + buoc >so_trang_toi_da:
        so_trang_label.configure(text=f"{so_trang_toi_da}/{so_trang_toi_da}")
        return so_trang_toi_da
    so_trang_label.configure(text=f"{int(trang.get()) + buoc}/{so_trang_toi_da}") 
    return int(trang.get()) + buoc
