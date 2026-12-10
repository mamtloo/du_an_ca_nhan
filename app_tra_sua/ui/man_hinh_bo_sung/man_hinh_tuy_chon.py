import tkinter as Tk
import customtkinter as ctk
def hien_thi_man_hinh_tuy_chon(man_hinh_chinh:ctk.CTkFrame):
    man_hinh_tuy_chon = ctk.CTkToplevel(man_hinh_chinh)
    man_hinh_tuy_chon.title("Tùy chọn thuộc tính sản phẩm")
    man_hinh_tuy_chon.geometry("900x600")
    man_hinh_tuy_chon.resizable(False,False)
    man_hinh_tuy_chon.rowconfigure(0,weight=1,uniform="hang")
    man_hinh_tuy_chon.columnconfigure(0,weight=1,uniform="cot")

    #TODO(chia thành 4 hàng )
    tuy_chon_frame = ctk.CTkFrame(man_hinh_tuy_chon,fg_color="#FFFFFF")
    tuy_chon_frame.rowconfigure(0,weight=1,uniform="hang")
    tuy_chon_frame.rowconfigure(1,weight=6,uniform="hang")
    tuy_chon_frame.rowconfigure(2,weight=3,uniform="hang")
    tuy_chon_frame.rowconfigure(3,weight=3,uniform="hang")
    tuy_chon_frame.columnconfigure(0,weight=1,uniform="cot")
    tuy_chon_frame.grid(row= 0, column=0,sticky="nsew")
    #sản phẩm đang chọn(3 cột)
    san_pham_dang_chon_frame = ctk.CTkFrame(tuy_chon_frame,fg_color="#1BC567",bg_color="#1BC567")
    san_pham_dang_chon_frame.rowconfigure(0,weight = 1,uniform="hang")
    san_pham_dang_chon_frame.columnconfigure(0,weight=6,uniform="cot")
    san_pham_dang_chon_frame.columnconfigure(1,weight=2,uniform="cot")
    san_pham_dang_chon_frame.columnconfigure(2,weight=2,uniform="cot")
    san_pham_dang_chon_frame.grid(row=0,column=0,sticky="nsew")

    #label sản phẩm đang chọn
    san_pham_dang_chon_label = ctk.CTkLabel(
        san_pham_dang_chon_frame,
        bg_color="#FFFFFF",
        text="Sữa tươi trân châu đường đen",
        text_color="#000000",
        font =('arial',20,"bold"),
        )
    san_pham_dang_chon_label.grid(row=0,column=0,sticky="nsew")
    #chọn topping
    chon_topping_frame = ctk.CTkFrame(tuy_chon_frame,fg_color="#DA1414",bg_color="#DA1414")
    chon_topping_frame.grid(row = 1 ,column=0,sticky="nsew")
    #chọn định lượng đường
    duong_frame = ctk.CTkFrame(tuy_chon_frame,fg_color="#1BC567",bg_color="#1BC567")
    duong_frame.grid(row = 2,column =0,sticky ="nsew")
    #chọn định lượng đá
    da_frame = ctk.CTkFrame(tuy_chon_frame,fg_color="#DA1414",bg_color="#DA1414")
    da_frame.grid(row = 3 , column = 0 ,sticky="nsew")

    return man_hinh_tuy_chon