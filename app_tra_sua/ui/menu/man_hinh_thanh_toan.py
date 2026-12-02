import tkinter as tk
import customtkinter as ctk
def hien_thi_thanh_toan (man_hinh_nen:tk.Frame):
    man_hinh_thanh_toan = tk.Frame(man_hinh_nen , bg ="#FFFFFF")
    man_hinh_thanh_toan.rowconfigure(0,weight=1,uniform="hang")
    man_hinh_thanh_toan.rowconfigure(1,weight=7,uniform="hang")
    man_hinh_thanh_toan.rowconfigure(2,weight=1,uniform="hang")
    man_hinh_thanh_toan.rowconfigure(3,weight=1,uniform="hang")
    man_hinh_thanh_toan.columnconfigure(0,weight=1,uniform="cot")
    man_hinh_thanh_toan.grid(row=0,column=1,sticky="nsew")

    #TODO: mã số đơn hàng
    ma_so_don_hang_frame =tk.Frame(man_hinh_thanh_toan,bg="#0033FF")
    ma_so_don_hang_frame.grid(row=0,column=0,sticky="nsew")

    #TODO: số lượng sản phẩm
    so_luong_san_pham_frame = tk.Frame(man_hinh_thanh_toan,bg="#FF0000")
    so_luong_san_pham_frame.grid(row =1 ,column=0,sticky="nsew")
    #TODO: chia thành 5 hàng
    for hang in range(5):
        so_luong_san_pham_frame.rowconfigure(hang,weight=1,uniform="hang")

    #TODO: tính tiền
    tinh_tien_frame = tk.Frame(man_hinh_thanh_toan,bg="#000000")
    tinh_tien_frame.grid(row=2,column=0,sticky="nsew")

    #TODO: thanh_toan
    thanh_toan_frame = tk.Frame(man_hinh_thanh_toan,bg="#FF00FF")
    thanh_toan_frame.grid(row=3,column=0,sticky="nsew")

    return man_hinh_thanh_toan