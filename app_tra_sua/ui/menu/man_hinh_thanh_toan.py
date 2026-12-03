import tkinter as tk
import customtkinter as ctk
def hien_thi_thanh_toan (man_hinh_nen:ctk.Frame):
    man_hinh_thanh_toan = ctk.CTkFrame(
        man_hinh_nen ,
        border_width=10 ,
        border_color=("#3016C4"),
        corner_radius=12
        )
    man_hinh_thanh_toan.rowconfigure(0,weight=1,uniform="hang")
    man_hinh_thanh_toan.rowconfigure(1,weight=7,uniform="hang")
    man_hinh_thanh_toan.rowconfigure(2,weight=1,uniform="hang")
    man_hinh_thanh_toan.rowconfigure(3,weight=1,uniform="hang")
    man_hinh_thanh_toan.columnconfigure(0,weight=1,uniform="cot")
    man_hinh_thanh_toan.grid(row=0,column=1,sticky="nsew")

    #TODO: tìm kiếm sản phẩm
    tim_kiem_san_pham_da_chon_frame = tk.Frame(man_hinh_thanh_toan,bg="#FFFFFF")
    tim_kiem_san_pham_da_chon_frame.grid(row=0,column=0,sticky="nsew",padx = 10,pady = (10,0))
    tim_kiem_san_pham_da_chon_frame.rowconfigure(0,weight=1,uniform="hang")
    tim_kiem_san_pham_da_chon_frame.columnconfigure(0,weight=1,uniform="cot")

    khung_tim_kiem = ctk.CTkEntry(tim_kiem_san_pham_da_chon_frame,
    placeholder_text="Tìm đồ uống đã chọn",
    corner_radius=1000,
    border_color="#5209B9"
    )
    khung_tim_kiem.grid(row=0,column=0,sticky="ew",padx=(0,100))

    #TODO: số lượng sản phẩm
    san_pham_frame = tk.Frame(man_hinh_thanh_toan,bg="#FFFFFF")
    san_pham_frame.grid(row =1 ,column=0,sticky="nsew",padx=10)
    

    #chia thành 5 hàng,4 cột
    for hang in range(5):
        san_pham_frame.rowconfigure(hang,weight=1,uniform="hang")
    for cot in range(4):
        san_pham_frame.columnconfigure(cot,weight=1,uniform="cot")

    # ô sản phẩm 
    so_luong_san_pham_frame = tk.Frame(san_pham_frame,bg="#FFFFFF")
    so_luong_san_pham_frame.columnconfigure(0,weight=1,uniform="cot")
    so_luong_san_pham_frame.rowconfigure(0,weight=1,uniform="hang")
    so_luong_san_pham_frame.grid(row=0,column=1,sticky="nsew")

    so_luong = tk.StringVar(value=1)
    so_luong_san_pham_entry = ctk.CTkEntry(so_luong_san_pham_frame,
        corner_radius=1000,
        textvariable=so_luong,
        justify = "center"
    )

    tang_san_pham_button = ctk.CTkButton(so_luong_san_pham_frame,text="+",width=20,height=20,fg_color = "#000000")
    tang_san_pham_button.place(relx=0.9,rely=0.5,anchor="e")

    giam_san_pham_button = ctk.CTkButton(so_luong_san_pham_frame,text="-",width=20,height=20,fg_color = "#000000")
    giam_san_pham_button.place(relx=0.1,rely=0.5,anchor="w")

    so_luong_san_pham_entry.grid(row=0,column=0)
    #TODO: tính tiền
    tinh_tien_frame = tk.Frame(man_hinh_thanh_toan,bg="#000000")
    tinh_tien_frame.grid(row=2,column=0,sticky="nsew",padx=10)

    #TODO: thanh_toan
    thanh_toan_frame = tk.Frame(man_hinh_thanh_toan,bg="#FF00FF")
    thanh_toan_frame.grid(row=3,column=0,sticky="nsew",padx=10,pady=(0,10))

    return man_hinh_thanh_toan