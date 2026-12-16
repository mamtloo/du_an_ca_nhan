import tkinter as tk
from logic import ket_noi
import sqlite3 
def xoa_trang_menu(frame:tk.Frame):
    for phan_tu in frame.winfo_children():
        phan_tu.destroy()

#hàm lấy dữ liệu theo bảng
def lay_data(cau_truy_van:str):
    conn = ket_noi()
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute(cau_truy_van)
    data = cursor.fetchall()
    conn.close()
    return data



