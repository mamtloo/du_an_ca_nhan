import tkinter as Tk
import customtkinter as ctk
def hien_thi_size_button(cha,text,row,column,padx_trai,padx_phai):
    size_button = ctk.CTkButton(cha,fg_color="#FFFFFF",
                    text=text,height=60,width=200,
                    font=("arial",16,"bold"),anchor="center",
                    corner_radius=15,border_color="#C9B296",
                    border_width=2,text_color="#2E1F15")
    size_button.grid(row=row,column=column,sticky="n",padx=(padx_trai,padx_phai),pady=15)

def hien_thi_luong_da_button(cha,text,row,column,padx_trai,padx_phai):
    size_button = ctk.CTkButton(cha,fg_color="#FFFFFF",
                    text=text,height=40,width=200,
                    font=("arial",16,"bold"),anchor="center",
                    corner_radius=15,border_color="#C9B296",
                    border_width=2,text_color="#2E1F15")
    size_button.grid(row=row,column=column,sticky="n",padx=(padx_trai,padx_phai),pady=15)

def hien_thi_luong_duong_button(cha,text,row,column,padx_trai,padx_phai):
    luong_duong_button = ctk.CTkButton(cha,fg_color="#FFFFFF",
                    text=text,height=40,width=200,
                    font=("arial",16,"bold"),anchor="center",
                    corner_radius=15,border_color="#C9B296",
                    border_width=2,text_color="#2E1F15")
    luong_duong_button.grid(row=row,column=column,sticky="n",padx=(padx_trai,padx_phai),pady=15)

def hien_thi_man_hinh_tuy_chon(cha:ctk.CTkFrame):
    man_hinh_tuy_chon = ctk.CTkToplevel(cha) #hiển thị ra màn hình chính
    man_hinh_tuy_chon.title("Tùy chọn thuộc tính sản phẩm")
    man_hinh_tuy_chon.geometry("900x600")
    man_hinh_tuy_chon.resizable(False,False)
    man_hinh_tuy_chon.rowconfigure(0,weight=1,uniform="hang")
    man_hinh_tuy_chon.columnconfigure(0,weight=1,uniform="cot")

    #TODO(chia thành 2 cột )
    tuy_chon_frame = ctk.CTkFrame(man_hinh_tuy_chon,fg_color="#FFFFFF",bg_color="#FFFFFF")
    tuy_chon_frame.rowconfigure(0,weight=1,uniform="hang")
    tuy_chon_frame.columnconfigure(0,weight=7,uniform="cot")
    tuy_chon_frame.columnconfigure(1,weight=3,uniform="cot")
    tuy_chon_frame.grid(row= 0, column=0,sticky="nsew")

    #frame trái(4 hàng 1 cột)
    trai_frame = ctk.CTkFrame(tuy_chon_frame,fg_color="#F5EBDC",bg_color="#FFFFFF")
    trai_frame.columnconfigure(0,weight=1,uniform="cot")
    trai_frame.rowconfigure(0,weight=1,uniform="hang")
    trai_frame.rowconfigure(1,weight=1,uniform="hang")
    trai_frame.rowconfigure(2,weight=1,uniform="hang")
    trai_frame.rowconfigure(3,weight=2,uniform="hang")
    trai_frame.grid(row=0,column=0,sticky="nsew")

    #frame chọn size(3 cột 2 hàng)
    chon_size_frame = ctk.CTkFrame(trai_frame,fg_color="#F5EBDC")
    chon_size_frame.rowconfigure(0,weight=3,uniform="hang")
    chon_size_frame.rowconfigure(1,weight=7,uniform="hang")
    chon_size_frame.columnconfigure(0,weight=1,uniform="cot")
    chon_size_frame.columnconfigure(1,weight=1,uniform="cot")
    chon_size_frame.columnconfigure(2,weight=1,uniform="cot")
    chon_size_frame.grid(row=0,column=0,sticky="nsew")

    #label chọn size
    chon_size_label = ctk.CTkLabel(chon_size_frame,text ="Chọn size",text_color="#2E1F15",font=("arial",15,"bold"))
    chon_size_label.grid(row=0,column=0,sticky="ws",padx=(20,0))

    #button size 
    button_size_M = hien_thi_size_button(chon_size_frame,text="Size M\n500ml +0đ",row=1,column=0,padx_trai=20,padx_phai=0)
    button_size_L = hien_thi_size_button(chon_size_frame,text="Size L\n700ml +10.000đ",row=1,column=1,padx_trai=10,padx_phai=10)
    button_size_Xl = hien_thi_size_button(chon_size_frame,text="Size XL\n1000ml +15.000đ",row=1,column=2,padx_trai=0,padx_phai=20)

    #frame chọn lượng đường 
    luong_duong_frame = ctk.CTkFrame(trai_frame,fg_color="#F5EBDC")
    luong_duong_frame.rowconfigure(0,weight=3,uniform="hang")
    luong_duong_frame.rowconfigure(1,weight=7,uniform="hang")
    luong_duong_frame.columnconfigure(0,weight=1,uniform="cot")
    luong_duong_frame.columnconfigure(1,weight=1,uniform="cot")
    luong_duong_frame.columnconfigure(2,weight=1,uniform="cot")
    luong_duong_frame.columnconfigure(3,weight=1,uniform="cot")
    luong_duong_frame.columnconfigure(4,weight=1,uniform="cot")
    luong_duong_frame.grid(row=1,column=0,sticky="nsew")

    #label chọn lượng đường
    luong_duong_label = ctk.CTkLabel(luong_duong_frame,text ="Lượng đường",text_color="#2E1F15",font=("arial",15,"bold"))
    luong_duong_label.grid(row=0,column=0,sticky="ws",padx=(20,0))

    #chọn lượng đường button
    hien_thi_luong_duong_button(luong_duong_frame,text="0%",row =1,column=0,padx_trai=20,padx_phai=5)
    hien_thi_luong_duong_button(luong_duong_frame,text="30%",row =1,column=1,padx_trai=5,padx_phai=5)
    hien_thi_luong_duong_button(luong_duong_frame,text="50%",row =1,column=2,padx_trai=5,padx_phai=5)
    hien_thi_luong_duong_button(luong_duong_frame,text="70%",row =1,column=3,padx_trai=5,padx_phai=5)
    hien_thi_luong_duong_button(luong_duong_frame,text="100%",row =1,column=4,padx_trai=5,padx_phai=20)

    #frame chọn lượng đá 
    luong_da_frame = ctk.CTkFrame(trai_frame,fg_color="#F5EBDC")
    luong_da_frame.rowconfigure(0,weight=3,uniform="hang")
    luong_da_frame.rowconfigure(1,weight=7,uniform="hang")
    luong_da_frame.columnconfigure(0,weight=1,uniform="cot")
    luong_da_frame.columnconfigure(1,weight=1,uniform="cot")
    luong_da_frame.columnconfigure(2,weight=1,uniform="cot")
    luong_da_frame.columnconfigure(3,weight=1,uniform="cot")
    luong_da_frame.columnconfigure(4,weight=1,uniform="cot")
    luong_da_frame.grid(row=2,column=0,sticky="nsew")

    #label chọn lượng đá
    luong_da_label = ctk.CTkLabel(luong_da_frame,text ="Lượng đá",text_color="#2E1F15",font=("arial",15,"bold"))
    luong_da_label.grid(row=0,column=0,sticky="ws",padx=(20,0))

    #chọn lượng đá button
    hien_thi_luong_da_button(luong_da_frame,text="0%",row =1,column=0,padx_trai=20,padx_phai=5)
    hien_thi_luong_da_button(luong_da_frame,text="30%",row =1,column=1,padx_trai=5,padx_phai=5)
    hien_thi_luong_da_button(luong_da_frame,text="50%",row =1,column=2,padx_trai=5,padx_phai=5)
    hien_thi_luong_da_button(luong_da_frame,text="70%",row =1,column=3,padx_trai=5,padx_phai=5)
    hien_thi_luong_da_button(luong_da_frame,text="100%",row =1,column=4,padx_trai=5,padx_phai=20)



    #frame phải(1 cột 5 hàng)
    phai_frame = ctk.CTkFrame(tuy_chon_frame,fg_color="#FFFFFF",bg_color="#FFFFFF")
    phai_frame.columnconfigure(0,weight=1,uniform="cot")
    phai_frame.rowconfigure(0,weight=2,uniform="hang")
    phai_frame.rowconfigure(1,weight=1,uniform="hang")
    phai_frame.rowconfigure(2,weight=2,uniform="hang")
    phai_frame.rowconfigure(3,weight=2,uniform="hang")
    phai_frame.rowconfigure(4,weight=7,uniform="hang")
    phai_frame.grid(row=0,column=1,sticky="nsew")

    #label đồ uống đang chọn 

    #khóa màn hình chính khi mở màn hình tùy chọn
    man_hinh_tuy_chon.wait_visibility()
    man_hinh_tuy_chon.grab_set()
    return man_hinh_tuy_chon