import tkinter as tk
import customtkinter as ctk
from models import DoUong
def phan_loai(cha,ten,row,column):
    button = ctk.CTkButton(
        cha,
        width=140,
        height=40,
        text=ten,
        font=("arial",15,"bold"),
        fg_color="#DDDDDD",
        text_color="#000000",
        corner_radius=20
        )
    button.grid(row =row ,column=column)
def hien_thi_menu(man_hinh_nen:ctk.CTkFrame):
    man_hinh_menu =ctk.CTkFrame(
        man_hinh_nen,
        bg_color="#FFFFFF",
        border_width=8,
        border_color=("#3016C4"),
        corner_radius=12
        )
    man_hinh_menu.rowconfigure(0,weight=1,uniform="hang",)
    man_hinh_menu.rowconfigure(1,weight=8,uniform="hang")
    man_hinh_menu.rowconfigure(2,weight=1,uniform="hang")
    man_hinh_menu.columnconfigure(0,weight=1,uniform="cot")
    man_hinh_menu.grid(row=0,column=0,sticky="nsew")

    #TODO: phân loại (7 cột , 1 hàng)
    phan_loai_frame = tk.Frame(man_hinh_menu,bg="#FFFFFF")
    phan_loai_frame.grid(row=0,column=0,sticky="nsew",padx=8,pady=(8,0))

    phan_loai_frame.rowconfigure(0,weight=1,uniform="hang")
    phan_loai_frame.columnconfigure(0,weight=4,uniform="cot")
    phan_loai_frame.columnconfigure(1,weight=4,uniform="cot")
    phan_loai_frame.columnconfigure(2,weight=4,uniform="cot")
    phan_loai_frame.columnconfigure(3,weight=4,uniform="cot")
    phan_loai_frame.columnconfigure(4,weight=4,uniform="cot")
    phan_loai_frame.columnconfigure(5,weight=4,uniform="cot")
    phan_loai_frame.columnconfigure(6,weight=2,uniform="cot")

    #phân loại: trà sữa 
    phan_loai(phan_loai_frame,"Trà sữa",0,0)
    
    #phân loại: trà sữa kem
    phan_loai(phan_loai_frame,"Trà sữa kem ",0,1)

    #phân loại:trà trái cây
    phan_loai(phan_loai_frame,"Trà trái cây ",0,2)

    #phân loại:
    phan_loai(phan_loai_frame,"Latte ",0,3)

    #phân loại:
    phan_loai(phan_loai_frame,"Sữa chua ",0,4)
    
    #phân loại:
    phan_loai(phan_loai_frame,"Topping",0,5)

    #tìm kiếm sản phẩm
    tim_kiem_button =ctk.CTkButton(
            phan_loai_frame,
            width = 30,
            height =30,
            corner_radius=15,
            border_color="#5209B9",
            border_width=2,
            text ="🔍",
            font=("arial",30,"bold"),
            fg_color="#FFFFFF",
            text_color="#000000"
            )
    tim_kiem_button.grid(row=0,column=6)
    #TODO: menu
    danh_muc_san_pham = [
        DoUong("Nước lọc","L",25000), 
        DoUong("Hồng trà sữa","Xl",35000), 
        DoUong("Hồng trà sữa","M",15000),
        DoUong("Trà sữa nhài","L",25000), 
        DoUong("Trà sữa nhài","Xl",35000), 
        DoUong("Trà sữa nhài","M",15000),
        DoUong("Trà sữa thái xanh","L",25000), 
        DoUong("Trà sữa thái xanh","Xl",35000), 
        DoUong("Trà sữa thái xanh","M",15000),
        DoUong("Trà sữa thái xanh","M",15000),
        DoUong("Trà sữa thái xanh","M",15000),
        DoUong("Trà sữa thái xanh","M",15000),
        DoUong("Trà sữa thái xanh","M",15000),
        DoUong("Trà sữa thái xanh","M",15000),
        DoUong("Trà sữa thái xanh","M",15000),
        DoUong("Trà sữa thái xanh","M",15000),
        DoUong("Trà sữa thái xanh","M",15000),
        DoUong("Trà hạt nhài","M",50000)
                ]
    menu_frame = tk.Frame(man_hinh_menu,bg="#FFFFFF")
    for hang in range(3):
        menu_frame.rowconfigure(hang,weight=1,uniform="hang")

    for cot in range(5):
        menu_frame.columnconfigure(cot,weight=1,uniform="cot") 

    menu_frame.grid(row=1,column=0,sticky="nsew",padx=8)
    
    for index,do_uong in enumerate(danh_muc_san_pham):
        if index<=14:
            nut_do_uong = ctk.CTkButton(
                menu_frame,corner_radius=10,text=do_uong.ten,fg_color="#888888",text_color="#000000",font=("arial",20,"bold")
                )
            if index%5==0:
                nut_do_uong.grid(row=index//5,column=index%5,sticky="nsew",padx=(15,10),pady=10)
            elif index%5==4:
                nut_do_uong.grid(row=index//5,column=index%5,sticky="nsew",padx=(5,15),pady=10)   
            else:
                nut_do_uong.grid(row=index//5,column=index%5,sticky="nsew",padx=(5,10),pady=10)
        

    #TODO: chân trang
    chan_trang_frame = tk.Frame(man_hinh_menu,bg="#FFFFFF")
    chan_trang_frame.grid(row=2,column=0,sticky="nsew",padx = 8 ,pady=(0,10))

    chan_trang_frame.columnconfigure(0,weight=7,uniform="cot")
    chan_trang_frame.columnconfigure(1,weight=3,uniform="cot")
    chan_trang_frame.rowconfigure(0,weight=1,uniform="hang")

    #thông tin thêm 
    thong_tin_them_frame = tk.Frame(chan_trang_frame,bg="#FFFFFF")
    thong_tin_them_frame.columnconfigure(0,weight=4,uniform="cot")
    thong_tin_them_frame.columnconfigure(1,weight=10,uniform="cot")
    thong_tin_them_frame.rowconfigure(0,weight=1,uniform="hang")
    so_dien_thoai_label = tk.Label(thong_tin_them_frame,
    text="☎ hotline: 0354253505",
    font=("arial",15,"bold"),
    bg="#FFFFFF"
    )
    so_dien_thoai_label.grid(column=0,row=0,sticky="w",padx =(15,0))

    phien_ban_label = tk.Label(thong_tin_them_frame,
        text="Phiên bản: 0.0.3.6",
        font=("arial",15,"bold"),
        bg="#FFFFFF"
        )
    phien_ban_label.grid(column=1,row=0,sticky="w")

    thong_tin_them_frame.grid(row=0,column=0,sticky="nsew")


    #đổi trang
    doi_trang_frame = tk.Frame(chan_trang_frame,bg="#FFFFFF")
    doi_trang_frame.columnconfigure(0,weight = 6 ,uniform="cot")
    doi_trang_frame.columnconfigure(1,weight = 2 ,uniform="cot")
    doi_trang_frame.columnconfigure(2,weight = 2 ,uniform="cot")
    doi_trang_frame.rowconfigure(0,weight = 1 ,uniform="hang")
    doi_trang_frame.grid(row=0,column=1,sticky="nsew")



    so_trang_label = tk.Label(doi_trang_frame,text="1/3",font=("arial",18,"bold"),bg="#FFFFFF")
    so_trang_label.grid(row=0,column=0,sticky="e")
    trang_truoc_button=ctk.CTkButton(
        doi_trang_frame,
        corner_radius=1000,text="◀",
        fg_color="#888888",
        text_color="#000000",
        width = 40,
        height =40,
        font=("arial",18)
        )
    trang_truoc_button.grid(row=0,column=1,sticky="e")
    trang_sau_button = ctk.CTkButton(
        doi_trang_frame,
        corner_radius=1000,
        text="▶",
        fg_color="#888888",
        text_color="#000000",
        width = 40,
        height= 40,
        font=("arial",18)
        )
    trang_sau_button.grid(row=0,column=2,sticky="w")


    
    return man_hinh_menu