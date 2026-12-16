import tkinter as tk
def check_so(so_luong :tk.StringVar):
    if not so_luong.get().isdigit() :
        so_luong.set("1")
    elif int(so_luong.get()) >99:
        so_luong.set("99")
