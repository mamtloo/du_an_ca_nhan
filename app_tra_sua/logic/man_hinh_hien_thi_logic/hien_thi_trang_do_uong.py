import tkinter as tk
import customtkinter as ctk
def hien_thi_trang_do_uong(danh_muc_san_pham:list,menu_frame:tk.Tk,trang:int):
    for index,do_uong in enumerate(danh_muc_san_pham[15*(trang-1):15*trang]):
        nut_do_uong = ctk.CTkButton(
            menu_frame,corner_radius=10,
            text=do_uong.ten,
            fg_color="#888888",
            text_color="#000000",
            font=("arial",12,"bold")
            )
        if index%5==0:
            nut_do_uong.grid(row=index//5,column=index%5,sticky="nsew",padx=(15,10),pady=10)
        elif index%5==4:
            nut_do_uong.grid(row=index//5,column=index%5,sticky="nsew",padx=(5,15),pady=10)   
        else:
            nut_do_uong.grid(row=index//5,column=index%5,sticky="nsew",padx=(5,10),pady=10)

        nut_do_uong._text_label.configure(wraplength=100)
