import tkinter as tk
import customtkinter as ctk
from models import DoUong
def hien_thi_menu(man_hinh_nen:tk.Frame):
    man_hinh_menu =tk.Frame(man_hinh_nen,bg = "#FF9900")
    man_hinh_menu.rowconfigure(0,weight=1,uniform="hang")
    man_hinh_menu.rowconfigure(1,weight=8,uniform="hang")
    man_hinh_menu.rowconfigure(2,weight=1,uniform="hang")
    man_hinh_menu.columnconfigure(0,weight=1,uniform="cot")
    man_hinh_menu.grid(row=0,column=0,sticky="nsew")

    #TODO: chức năng 
    chuc_nang_frame = tk.Frame(man_hinh_menu,bg="#0033FF")
    chuc_nang_frame.grid(row=0,column=0,sticky="nsew")

    #TODO: menu
    danh_muc_san_pham = [
        DoUong("Hồng trà sữa","L",25000), 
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

    menu_frame.grid(row=1,column=0,sticky="nsew")
    
    for index,do_uong in enumerate(danh_muc_san_pham):
        if index<=14:
            nut_do_uong = ctk.CTkButton(
                menu_frame,corner_radius=10,text=do_uong.ten,fg_color="#888888",text_color="#000000"
                )
            if index%5==0:
                nut_do_uong.grid(row=index//5,column=index%5,sticky="nsew",padx=(15,10),pady=10)
            elif index%5==4:
                nut_do_uong.grid(row=index//5,column=index%5,sticky="nsew",padx=(5,15),pady=10)   
            else:
                nut_do_uong.grid(row=index//5,column=index%5,sticky="nsew",padx=(5,10),pady=10)
        

    #TODO: thông tin bổ sung
    thong_tin_bo_sung_frame = tk.Frame(man_hinh_menu,bg="#00EE00")
    thong_tin_bo_sung_frame.grid(row=2,column=0,sticky="nsew")
    
    thong_tin_bo_sung_frame.columnconfigure(0,weight=10,uniform="cot")
    thong_tin_bo_sung_frame.columnconfigure(1,weight=6,uniform="cot")
    thong_tin_bo_sung_frame.columnconfigure(2,weight=2,uniform="cot")
    thong_tin_bo_sung_frame.columnconfigure(3,weight=2,uniform="cot")
    thong_tin_bo_sung_frame.rowconfigure(0,weight=1,uniform="hang")

    trang_truoc=ctk.CTkButton(thong_tin_bo_sung_frame,corner_radius=10,text="<",fg_color="#888888",text_color="#000000")
    trang_truoc.grid(row=0,column=2,sticky="nsew")
    trang_sau = ctk.CTkButton(thong_tin_bo_sung_frame,corner_radius=10,text=">",fg_color="#888888",text_color="#000000")
    trang_sau.grid(row=0,column=3,sticky="nsew")

    
    return man_hinh_menu