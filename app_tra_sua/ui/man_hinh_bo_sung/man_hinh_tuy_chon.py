import tkinter as Tk
import customtkinter as ctk
def hien_thi_man_hinh_tuy_chon(man_hinh_chinh:ctk.CTkFrame):
    man_hinh_tuy_chon = ctk.CTkToplevel(man_hinh_chinh)
    man_hinh_tuy_chon.title("Tùy chọn thuộc tính sản phẩm")
    man_hinh_tuy_chon.geometry("900x600")

    return man_hinh_tuy_chon
