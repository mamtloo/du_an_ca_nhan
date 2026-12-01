import tkinter as tk
from models import DoUong
def hien_thi_menu(man_hinh_nen:tk.Frame):
    man_hinh_menu =tk.Frame(man_hinh_nen,bg = "#FF9900")
    man_hinh_menu.rowconfigure(0,weight=1,uniform="hang")
    man_hinh_menu.rowconfigure(1,weight=8,uniform="hang")
    man_hinh_menu.rowconfigure(2,weight=1,uniform="hang")
    man_hinh_menu.columnconfigure(0,weight=1,uniform="cot")
    man_hinh_menu.grid(row=0,column=0,sticky="nsew")
    #TODO: header 
    header_frame = tk.Frame(man_hinh_menu,bg="#0033FF")
    header_frame.grid(row=0,column=0,sticky="nsew")
    #TODO: content
    products = [DoUong("Hồng trà sữa","L",25000), DoUong("Hồng trà sữa","Xl",35000), DoUong("Hồng trà sữa","M",15000)]
    content_frame = tk.Frame(man_hinh_menu,bg="#FF3399")
    for hang in range(3):
        content_frame.rowconfigure(hang,weight=1,uniform="hang")

    for cot in range(5):
        content_frame.columnconfigure(cot,weight=1,uniform="cot")    
    content_frame.grid(row=1,column=0,sticky="nsew")

    for index,do_uong in enumerate(products):
        nut_do_uong = tk.Button()

    #TODO: footer
    footer_frame = tk.Frame(man_hinh_menu,bg="#00EE00")
    footer_frame.grid(row=2,column=0,sticky="nsew")    
    return man_hinh_menu