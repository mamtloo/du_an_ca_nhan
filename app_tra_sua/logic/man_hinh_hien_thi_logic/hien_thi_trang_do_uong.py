import tkinter as tk
import customtkinter as ctk
from logic.man_hinh_hien_thi_logic.danh_so_trang_logic import tang_giam_trang
from logic import xoa_trang_menu
def hien_thi_trang_do_uong(them_do_uong, danh_muc_san_pham:list,menu_frame:tk.Tk,trang:tk.StringVar,
                           so_trang_label:tk.Label,buoc:int,so_trang_toi_da:int):
    xoa_trang_menu(menu_frame)
    trang_moi = tang_giam_trang(so_trang_label,trang,buoc,so_trang_toi_da)
    trang.set(trang_moi) #lưu giá trị stringvar
    for index,do_uong in enumerate(danh_muc_san_pham[15*(trang_moi-1):15*trang_moi]):
        nut_do_uong = ctk.CTkButton(
            menu_frame,corner_radius=10,
            text=f"{do_uong.ten}\n\n\n{do_uong.gia} VNĐ",
            fg_color="#FFFFFF",
            text_color="#000000",
            font=("arial",12,"bold"),
            border_color="#DFCFB9",
            border_width=2,
            command= lambda do_uong_cua_nut=do_uong : them_do_uong(do_uong_cua_nut)
            )
        if index%5==0:
            nut_do_uong.grid(row=index//5,column=index%5,sticky="nsew",padx=(15,10),pady=10)
        elif index%5==4:
            nut_do_uong.grid(row=index//5,column=index%5,sticky="nsew",padx=(5,15),pady=10)   
        else:
            nut_do_uong.grid(row=index//5,column=index%5,sticky="nsew",padx=(5,10),pady=10)
        
        nut_do_uong._text_label.configure(wraplength=100)
#hiển thị trước khi bấm nút chuyển trang
def hien_thi_trang_do_uong_ban_dau(them_do_uong,danh_muc_san_pham:list,menu_frame:tk.Tk,trang:tk.StringVar =1):
    xoa_trang_menu(menu_frame)
    for index,do_uong in enumerate(danh_muc_san_pham[15*(trang-1):15*trang]):
        nut_do_uong = ctk.CTkButton(
            menu_frame,corner_radius=10,
            text=f"{do_uong.ten}\n\n\n{do_uong.gia} VNĐ",
            fg_color="#FFFFFF",
            text_color="#000000",
            font=("arial",12,"bold"),
            border_color="#DFCFB9",
            border_width=2,
            command= lambda do_uong_cua_nut=do_uong : them_do_uong(do_uong_cua_nut)
            )
        if index%5==0:
            nut_do_uong.grid(row=index//5,column=index%5,sticky="nsew",padx=(15,10),pady=10)
        elif index%5==4:
            nut_do_uong.grid(row=index//5,column=index%5,sticky="nsew",padx=(5,15),pady=10)   
        else:
            nut_do_uong.grid(row=index//5,column=index%5,sticky="nsew",padx=(5,10),pady=10)
        
        nut_do_uong._text_label.configure(wraplength=100)
