# import tkinter as Tk
# import customtkinter as ctk
# def hien_thi_size_button(cha,text,row,column,padx_trai,padx_phai):
#     size_button = ctk.CTkButton(cha,fg_color="#FFFFFF",
#                     text=text,height=60,width=150,
#                     font=("arial",15,"bold"),anchor="center",
#                     corner_radius=15,border_color="#C9B296",
#                     border_width=2,text_color="#2E1F15")
#     size_button.grid(row=row,column=column,sticky="n",padx=(padx_trai,padx_phai),pady=15)

# def hien_thi_luong_da_button(cha,text,row,column,padx_trai,padx_phai):
#     size_button = ctk.CTkButton(cha,fg_color="#FFFFFF",
#                     text=text,height=40,width=200,
#                     font=("arial",16,"bold"),anchor="center",
#                     corner_radius=15,border_color="#C9B296",
#                     border_width=2,text_color="#2E1F15")
#     size_button.grid(row=row,column=column,sticky="n",padx=(padx_trai,padx_phai),pady=15)

# def hien_thi_luong_duong_button(cha,text,row,column,padx_trai,padx_phai):
#     luong_duong_button = ctk.CTkButton(cha,fg_color="#FFFFFF",
#                     text=text,height=40,width=200,
#                     font=("arial",16,"bold"),anchor="center",
#                     corner_radius=15,border_color="#C9B296",
#                     border_width=2,text_color="#2E1F15")
#     luong_duong_button.grid(row=row,column=column,sticky="n",padx=(padx_trai,padx_phai),pady=15)

# def hien_thi_man_hinh_tuy_chon(cha:ctk.CTkFrame):
#     man_hinh_tuy_chon = ctk.CTkToplevel(cha) #hiển thị ra màn hình chính
#     man_hinh_tuy_chon.title("Tùy chọn thuộc tính sản phẩm")
#     man_hinh_tuy_chon.geometry("900x600")
#     man_hinh_tuy_chon.resizable(False,False)
#     man_hinh_tuy_chon.rowconfigure(0,weight=1,uniform="hang")
#     man_hinh_tuy_chon.columnconfigure(0,weight=1,uniform="cot")

#     #TODO(chia thành 2 cột )
#     tuy_chon_frame = ctk.CTkFrame(man_hinh_tuy_chon,fg_color="#FFFFFF",bg_color="#FFFFFF")
#     tuy_chon_frame.rowconfigure(0,weight=1,uniform="hang")
#     tuy_chon_frame.columnconfigure(0,weight=7,uniform="cot")
#     tuy_chon_frame.columnconfigure(1,weight=3,uniform="cot")
#     tuy_chon_frame.grid(row= 0, column=0,sticky="nsew")

#     #frame trái(4 hàng 1 cột)
#     trai_frame = ctk.CTkFrame(tuy_chon_frame,fg_color="#F5EBDC",bg_color="#FFFFFF")
#     trai_frame.columnconfigure(0,weight=1,uniform="cot")
#     trai_frame.rowconfigure(0,weight=1,uniform="hang")
#     trai_frame.rowconfigure(1,weight=1,uniform="hang")
#     trai_frame.rowconfigure(2,weight=1,uniform="hang")
#     trai_frame.rowconfigure(3,weight=3,uniform="hang")
#     trai_frame.grid(row=0,column=0,sticky="nsew")

#     #frame chọn size(3 cột 2 hàng)
#     chon_size_frame = ctk.CTkFrame(trai_frame,fg_color="#F5EBDC")
#     chon_size_frame.rowconfigure(0,weight=3,uniform="hang")
#     chon_size_frame.rowconfigure(1,weight=7,uniform="hang")
#     chon_size_frame.columnconfigure(0,weight=1,uniform="cot")
#     chon_size_frame.columnconfigure(1,weight=1,uniform="cot")
#     chon_size_frame.columnconfigure(2,weight=1,uniform="cot")
#     chon_size_frame.grid(row=0,column=0,sticky="nsew")

#     #label chọn size
#     chon_size_label = ctk.CTkLabel(chon_size_frame,text ="Chọn size",text_color="#2E1F15",font=("arial",15,"bold"))
#     chon_size_label.grid(row=0,column=0,sticky="sw",padx=(20,0))

#     #button size 
#     button_size_M = hien_thi_size_button(chon_size_frame,text="Size M (500ml)\n+0đ",row=1,column=0,padx_trai=20,padx_phai=0)
#     button_size_L = hien_thi_size_button(chon_size_frame,text="Size L (700ml)\n+10.000đ",row=1,column=1,padx_trai=10,padx_phai=10)
#     button_size_Xl = hien_thi_size_button(chon_size_frame,text="Size XL (1000ml)\n+15.000đ",row=1,column=2,padx_trai=0,padx_phai=20)

#     #frame chọn lượng đường 
#     luong_duong_frame = ctk.CTkFrame(trai_frame,fg_color="#F5EBDC")
#     luong_duong_frame.rowconfigure(0,weight=3,uniform="hang")
#     luong_duong_frame.rowconfigure(1,weight=7,uniform="hang")
#     luong_duong_frame.columnconfigure(0,weight=1,uniform="cot")
#     luong_duong_frame.columnconfigure(1,weight=1,uniform="cot")
#     luong_duong_frame.columnconfigure(2,weight=1,uniform="cot")
#     luong_duong_frame.columnconfigure(3,weight=1,uniform="cot")
#     luong_duong_frame.columnconfigure(4,weight=1,uniform="cot")
#     luong_duong_frame.grid(row=1,column=0,sticky="nsew")

#     #label chọn lượng đường
#     luong_duong_label = ctk.CTkLabel(luong_duong_frame,text ="Lượng đường",text_color="#2E1F15",font=("arial",15,"bold"))
#     luong_duong_label.grid(row=0,column=0,sticky="sw",padx=(20,0))

#     #chọn lượng đường button
#     hien_thi_luong_duong_button(luong_duong_frame,text="0%",row =1,column=0,padx_trai=20,padx_phai=5)
#     hien_thi_luong_duong_button(luong_duong_frame,text="30%",row =1,column=1,padx_trai=5,padx_phai=5)
#     hien_thi_luong_duong_button(luong_duong_frame,text="50%",row =1,column=2,padx_trai=5,padx_phai=5)
#     hien_thi_luong_duong_button(luong_duong_frame,text="70%",row =1,column=3,padx_trai=5,padx_phai=5)
#     hien_thi_luong_duong_button(luong_duong_frame,text="100%",row =1,column=4,padx_trai=5,padx_phai=20)

#     #frame chọn lượng đá (2 hàng 5 cột)
#     luong_da_frame = ctk.CTkFrame(trai_frame,fg_color="#F5EBDC")
#     luong_da_frame.rowconfigure(0,weight=3,uniform="hang")
#     luong_da_frame.rowconfigure(1,weight=7,uniform="hang")
#     luong_da_frame.columnconfigure(0,weight=1,uniform="cot")
#     luong_da_frame.columnconfigure(1,weight=1,uniform="cot")
#     luong_da_frame.columnconfigure(2,weight=1,uniform="cot")
#     luong_da_frame.columnconfigure(3,weight=1,uniform="cot")
#     luong_da_frame.columnconfigure(4,weight=1,uniform="cot")
#     luong_da_frame.grid(row=2,column=0,sticky="nsew")

#     #label chọn lượng đá
#     luong_da_label = ctk.CTkLabel(luong_da_frame,text ="Lượng đá",text_color="#2E1F15",font=("arial",15,"bold"))
#     luong_da_label.grid(row=0,column=0,sticky="sw",padx=(20,0))

#     #chọn lượng đá button
#     hien_thi_luong_da_button(luong_da_frame,text="0%",row =1,column=0,padx_trai=20,padx_phai=5)
#     hien_thi_luong_da_button(luong_da_frame,text="30%",row =1,column=1,padx_trai=5,padx_phai=5)
#     hien_thi_luong_da_button(luong_da_frame,text="50%",row =1,column=2,padx_trai=5,padx_phai=5)
#     hien_thi_luong_da_button(luong_da_frame,text="70%",row =1,column=3,padx_trai=5,padx_phai=5)
#     hien_thi_luong_da_button(luong_da_frame,text="100%",row =1,column=4,padx_trai=5,padx_phai=20)

#     #frame chọn topping(2 hàng 1 cột )
#     chon_topping_frame =ctk.CTkFrame(trai_frame,fg_color="#F5EBDC")
#     chon_topping_frame.columnconfigure(0,weight=1,uniform="cot")
#     chon_topping_frame.rowconfigure(0,weight=1,uniform="hang")
#     chon_topping_frame.rowconfigure(1,weight=9,uniform="hang")
#     chon_topping_frame.grid(row =3 ,column =0 ,sticky="nw")

#     #frame chọn topping hàng trên(1 hàng 3 cột)
#     chon_topping_tren_frame = ctk.CTkFrame(chon_topping_frame,fg_color="#F5EBDC")
#     chon_topping_tren_frame.rowconfigure(0,weight=1,uniform="hang")
#     chon_topping_tren_frame.columnconfigure(0,weight=2,uniform="cot")
#     chon_topping_tren_frame.columnconfigure(1,weight=6,uniform="cot")
#     chon_topping_tren_frame.columnconfigure(2,weight=2,uniform="cot")
#     chon_topping_tren_frame.grid(row =0 , column =0 ,sticky="nsew" )
#     #label chọn topping
#     chon_topping_label = ctk.CTkLabel(chon_topping_tren_frame,fg_color="#F5EBDC",text ="Chọn topping",text_color="#2E1F15",font=("arial",15,"bold"))
#     chon_topping_label.grid(row = 0 , column = 0 ,sticky="sw",padx=(20,0))
#     #nút chọn topping

#     #frame phải(1 cột 5 hàng)
#     phai_frame = ctk.CTkFrame(tuy_chon_frame,fg_color="#FFFFFF",bg_color="#FFFFFF")
#     phai_frame.columnconfigure(0,weight=1,uniform="cot")
#     phai_frame.rowconfigure(0,weight=2,uniform="hang")
#     phai_frame.rowconfigure(1,weight=1,uniform="hang")
#     phai_frame.rowconfigure(2,weight=2,uniform="hang")
#     phai_frame.rowconfigure(3,weight=2,uniform="hang")
#     phai_frame.rowconfigure(4,weight=7,uniform="hang")
#     phai_frame.grid(row=0,column=1,sticky="nsew")


#     #label đồ uống đang chọn 

#     #khóa màn hình chính khi mở màn hình tùy chọn
#     man_hinh_tuy_chon.wait_visibility()
#     man_hinh_tuy_chon.grab_set()
#     return man_hinh_tuy_chon






import tkinter as Tk
import customtkinter as ctk
def hien_thi_size_button(cha,text,row,column,padx_trai,padx_phai):
    size_button = ctk.CTkButton(cha,fg_color="#FFFFFF",
                    text=text,height=60,width=150,
                    font=("arial",15,"bold"),anchor="w",
                    corner_radius=15,border_color="#C9B296",
                    border_width=2,text_color="#2E1F15")
    size_button.grid(row=row,column=column,sticky="n",padx=(padx_trai,padx_phai),pady=15)
    return size_button

def hien_thi_luong_da_button(cha,text,row,column,padx_trai,padx_phai):
    size_button = ctk.CTkButton(cha,fg_color="#FFFFFF",
                    text=text,height=40,width=200,
                    font=("arial",16,"bold"),anchor="center",
                    corner_radius=15,border_color="#C9B296",
                    border_width=2,text_color="#2E1F15")
    size_button.grid(row=row,column=column,sticky="n",padx=(padx_trai,padx_phai),pady=15)
    return size_button

def hien_thi_luong_duong_button(cha,text,row,column,padx_trai,padx_phai):
    luong_duong_button = ctk.CTkButton(cha,fg_color="#FFFFFF",
                    text=text,height=40,width=200,
                    font=("arial",16,"bold"),anchor="center",
                    corner_radius=15,border_color="#C9B296",
                    border_width=2,text_color="#2E1F15")
    luong_duong_button.grid(row=row,column=column,sticky="n",padx=(padx_trai,padx_phai),pady=15)

    return luong_duong_button

MAU_CHINH = "#9C4A1F"

def hien_thi_topping_button(cha,text,row,column):
    topping_button = ctk.CTkButton(cha,fg_color="#FFFFFF",
                    text=text,height=50,width=170,
                    font=("arial",12,"bold"),anchor="w",
                    corner_radius=10,border_color="#C9B296",
                    border_width=2,text_color="#2E1F15")
    topping_button.grid(row=row,column=column,sticky="ew",padx=5,pady=5)
    return topping_button

def hien_thi_dong_thong_tin(cha,ten,gia_tri,row):
    ctk.CTkLabel(cha,text=ten,text_color="#7A6A5A",font=("arial",12)).grid(row=row,column=0,sticky="w",pady=3)
    gia_tri_label = ctk.CTkLabel(cha,text=gia_tri,text_color="#2E1F15",font=("arial",12,"bold"))
    gia_tri_label.grid(row=row,column=1,sticky="e",pady=3)
    return gia_tri_label

#dữ liệu tùy chọn (khớp với các nút bên dưới, theo đúng thứ tự hiển thị)
DANH_SACH_SIZE = [("M",0),("L",10000),("XL",15000)]
DANH_SACH_MUC = ["0%","30%","50%","70%","100%"] #dùng chung cho lượng đường và lượng đá
DANH_SACH_TOPPING = [("Trân châu đen",8000),("Trân châu trắng",8000),("Thạch dừa",7000),
                     ("Pudding trứng",10000),("Kem cheese",12000),("Sương sáo",7000)]
DO_UONG_MAC_DINH = {"ten":"Trà sữa trân châu","gia":35000}

def dinh_dang_tien(so_tien):
    return f"{so_tien:,.0f}".replace(",",".") + "đ"

def lay_nut(frame):
    return [w for w in frame.winfo_children() if isinstance(w,ctk.CTkButton)]

def to_mau_nut(nut,dang_chon):
    if dang_chon:
        nut.configure(fg_color=MAU_CHINH,hover_color=MAU_CHINH,border_color=MAU_CHINH,text_color="#FFFFFF")
    else:
        nut.configure(fg_color="#FFFFFF",hover_color="#F5EBDC",border_color="#C9B296",text_color="#2E1F15")

def hien_thi_man_hinh_tuy_chon(cha:ctk.CTkFrame,do_uong:dict=None,them_do_uong=None):
    #do_uong: {"ten":..., "gia":...} đồ uống được bấm ở menu
    #them_do_uong: hàm callback (do hien_thi_thanh_toan trả về) nhận dict đồ uống đã tùy chọn
    do_uong = do_uong or DO_UONG_MAC_DINH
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
    trai_frame.rowconfigure(3,weight=3,uniform="hang")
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
    chon_size_label.grid(row=0,column=0,sticky="sw",padx=(20,0))

    #button size 
    button_size_M = hien_thi_size_button(chon_size_frame,text="Size M (500ml)\n+0đ",row=1,column=0,padx_trai=20,padx_phai=0)
    button_size_L = hien_thi_size_button(chon_size_frame,text="Size L (700ml)\n+10.000đ",row=1,column=1,padx_trai=10,padx_phai=10)
    button_size_Xl = hien_thi_size_button(chon_size_frame,text="Size XL (1000ml)\n+15.000đ",row=1,column=2,padx_trai=0,padx_phai=20)
    button_size_M.configure(fg_color=MAU_CHINH,hover_color=MAU_CHINH,border_color=MAU_CHINH,text_color="#FFFFFF")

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
    luong_duong_label.grid(row=0,column=0,sticky="sw",padx=(20,0))

    #chọn lượng đường button
    hien_thi_luong_duong_button(luong_duong_frame,text="0%",row =1,column=0,padx_trai=20,padx_phai=5)
    hien_thi_luong_duong_button(luong_duong_frame,text="30%",row =1,column=1,padx_trai=5,padx_phai=5)
    nut_duong_50 = hien_thi_luong_duong_button(luong_duong_frame,text="50%",row =1,column=2,padx_trai=5,padx_phai=5)
    nut_duong_50.configure(fg_color=MAU_CHINH,hover_color=MAU_CHINH,border_color=MAU_CHINH,text_color="#FFFFFF")
    hien_thi_luong_duong_button(luong_duong_frame,text="70%",row =1,column=3,padx_trai=5,padx_phai=5)
    hien_thi_luong_duong_button(luong_duong_frame,text="100%",row =1,column=4,padx_trai=5,padx_phai=20)

    #frame chọn lượng đá (2 hàng 5 cột)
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
    luong_da_label.grid(row=0,column=0,sticky="sw",padx=(20,0))

    #chọn lượng đá button
    hien_thi_luong_da_button(luong_da_frame,text="0%",row =1,column=0,padx_trai=20,padx_phai=5)
    hien_thi_luong_da_button(luong_da_frame,text="30%",row =1,column=1,padx_trai=5,padx_phai=5)
    nut_da_50 = hien_thi_luong_da_button(luong_da_frame,text="50%",row =1,column=2,padx_trai=5,padx_phai=5)
    nut_da_50.configure(fg_color=MAU_CHINH,hover_color=MAU_CHINH,border_color=MAU_CHINH,text_color="#FFFFFF")
    hien_thi_luong_da_button(luong_da_frame,text="70%",row =1,column=3,padx_trai=5,padx_phai=5)
    hien_thi_luong_da_button(luong_da_frame,text="100%",row =1,column=4,padx_trai=5,padx_phai=20)

    #frame chọn topping(2 hàng 1 cột )
    chon_topping_frame =ctk.CTkFrame(trai_frame,fg_color="#F5EBDC")
    chon_topping_frame.columnconfigure(0,weight=1,uniform="cot")
    chon_topping_frame.rowconfigure(0,weight=1,uniform="hang")
    chon_topping_frame.rowconfigure(1,weight=9,uniform="hang")
    chon_topping_frame.grid(row =3 ,column =0 ,sticky="nsew")

    #frame chọn topping hàng trên(1 hàng 3 cột)
    chon_topping_tren_frame = ctk.CTkFrame(chon_topping_frame,fg_color="#F5EBDC")
    chon_topping_tren_frame.rowconfigure(0,weight=1,uniform="hang")
    chon_topping_tren_frame.columnconfigure(0,weight=2,uniform="cot")
    chon_topping_tren_frame.columnconfigure(1,weight=6,uniform="cot")
    chon_topping_tren_frame.columnconfigure(2,weight=2,uniform="cot")
    chon_topping_tren_frame.grid(row =0 , column =0 ,sticky="nsew" )
    #label chọn topping
    chon_topping_label = ctk.CTkLabel(chon_topping_tren_frame,fg_color="#F5EBDC",text ="Chọn topping",text_color="#2E1F15",font=("arial",15,"bold"))
    chon_topping_label.grid(row = 0 , column = 0 ,sticky="sw",padx=(20,0))
    #nút chọn topping
    chon_nhieu_label = ctk.CTkLabel(chon_topping_tren_frame,text="Chọn nhiều",text_color="#7A6A5A",font=("arial",12))
    chon_nhieu_label.grid(row=0,column=2,sticky="se",padx=(0,20))

    #lưới topping (2 hàng 3 cột)
    topping_luoi_frame = ctk.CTkFrame(chon_topping_frame,fg_color="#F5EBDC")
    topping_luoi_frame.columnconfigure(0,weight=1,uniform="cot")
    topping_luoi_frame.columnconfigure(1,weight=1,uniform="cot")
    topping_luoi_frame.columnconfigure(2,weight=1,uniform="cot")
    topping_luoi_frame.grid(row=1,column=0,sticky="new",padx=15)
    hien_thi_topping_button(topping_luoi_frame,"Trân châu đen\n+8.000đ",0,0)
    hien_thi_topping_button(topping_luoi_frame,"Trân châu trắng\n+8.000đ",0,1)
    hien_thi_topping_button(topping_luoi_frame,"Thạch dừa\n+7.000đ",0,2)
    hien_thi_topping_button(topping_luoi_frame,"Pudding trứng\n+10.000đ",1,0)
    hien_thi_topping_button(topping_luoi_frame,"Kem cheese\n+12.000đ",1,1)
    hien_thi_topping_button(topping_luoi_frame,"Sương sáo\n+7.000đ",1,2)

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
    ten_frame = ctk.CTkFrame(phai_frame,fg_color="#FFFFFF")
    ten_frame.grid(row=0,column=0,sticky="nw",padx=20,pady=(20,0))
    ctk.CTkLabel(ten_frame,text=do_uong["ten"],text_color="#2E1F15",font=("arial",17,"bold")).grid(row=0,column=0,sticky="w")
    ctk.CTkLabel(ten_frame,text=f"Giá gốc {dinh_dang_tien(do_uong['gia'])}",text_color="#7A6A5A",font=("arial",12)).grid(row=1,column=0,sticky="w")

    #thông tin lựa chọn hiện tại
    thong_tin_frame = ctk.CTkFrame(phai_frame,fg_color="#FFFFFF")
    thong_tin_frame.columnconfigure(0,weight=1)
    thong_tin_frame.columnconfigure(1,weight=1)
    thong_tin_frame.grid(row=1,column=0,rowspan=3,sticky="new",padx=20)
    duong_ngan = ctk.CTkFrame(thong_tin_frame,height=1,fg_color="#E8DCCB")
    duong_ngan.grid(row=0,column=0,columnspan=2,sticky="ew",pady=(0,8))
    size_gia_tri = hien_thi_dong_thong_tin(thong_tin_frame,"Size","M",1)
    duong_gia_tri = hien_thi_dong_thong_tin(thong_tin_frame,"Đường","50%",2)
    da_gia_tri = hien_thi_dong_thong_tin(thong_tin_frame,"Đá","50%",3)
    topping_gia_tri = hien_thi_dong_thong_tin(thong_tin_frame,"Topping","Không",4)

    #tổng cộng + nút hành động
    tong_cong_frame = ctk.CTkFrame(phai_frame,fg_color="#FFFFFF")
    tong_cong_frame.columnconfigure(0,weight=1)
    tong_cong_frame.columnconfigure(1,weight=1)
    tong_cong_frame.grid(row=4,column=0,sticky="sew",padx=20,pady=(0,20))
    ctk.CTkLabel(tong_cong_frame,text="Tổng cộng",text_color="#7A6A5A",font=("arial",12)).grid(row=0,column=0,sticky="sw")
    tong_cong_gia_tri = ctk.CTkLabel(tong_cong_frame,text=dinh_dang_tien(do_uong["gia"]),text_color="#2E1F15",font=("arial",22,"bold"))
    tong_cong_gia_tri.grid(row=0,column=1,sticky="se")
    them_gio_button = ctk.CTkButton(tong_cong_frame,text="Thêm vào giỏ",height=40,corner_radius=10,
                    fg_color=MAU_CHINH,hover_color="#7F3B17",text_color="#FFFFFF",font=("arial",13,"bold"))
    them_gio_button.grid(row=1,column=0,columnspan=2,sticky="ew",pady=(12,8))
    dat_lai_button = ctk.CTkButton(tong_cong_frame,text="Đặt lại",height=36,corner_radius=10,
                    fg_color="#FFFFFF",hover_color="#F5EBDC",border_color="#C9B296",border_width=1,
                    text_color="#2E1F15",font=("arial",12,"bold"))
    dat_lai_button.grid(row=2,column=0,columnspan=2,sticky="ew")
 

    #xử lý chọn thuộc tính (mặc định: Size M, đường 50%, đá 50%, không topping)
    trang_thai = {"size":0,"duong":2,"da":2,"topping":set()}
    nut_size = lay_nut(chon_size_frame)
    nut_duong = lay_nut(luong_duong_frame)
    nut_da = lay_nut(luong_da_frame)
    nut_topping = lay_nut(topping_luoi_frame)
    topping_gia_tri.configure(wraplength=110,justify="right")

    def tinh_tong():
        gia_size = DANH_SACH_SIZE[trang_thai["size"]][1]
        gia_topping = sum(DANH_SACH_TOPPING[i][1] for i in trang_thai["topping"])
        return do_uong["gia"] + gia_size + gia_topping

    def ten_topping_da_chon():
        return [DANH_SACH_TOPPING[i][0] for i in sorted(trang_thai["topping"])]

    def cap_nhat():
        for i,nut in enumerate(nut_size):
            to_mau_nut(nut,i == trang_thai["size"])
        for i,nut in enumerate(nut_duong):
            to_mau_nut(nut,i == trang_thai["duong"])
        for i,nut in enumerate(nut_da):
            to_mau_nut(nut,i == trang_thai["da"])
        for i,nut in enumerate(nut_topping):
            to_mau_nut(nut,i in trang_thai["topping"])
        size_gia_tri.configure(text=DANH_SACH_SIZE[trang_thai["size"]][0])
        duong_gia_tri.configure(text=DANH_SACH_MUC[trang_thai["duong"]])
        da_gia_tri.configure(text=DANH_SACH_MUC[trang_thai["da"]])
        ten_topping = ten_topping_da_chon()
        topping_gia_tri.configure(text=", ".join(ten_topping) if ten_topping else "Không")
        tong_cong_gia_tri.configure(text=dinh_dang_tien(tinh_tong()))

    def chon_thuoc_tinh(khoa,vi_tri):
        trang_thai[khoa] = vi_tri
        cap_nhat()

    def bat_tat_topping(vi_tri):
        if vi_tri in trang_thai["topping"]:
            trang_thai["topping"].discard(vi_tri)
        else:
            trang_thai["topping"].add(vi_tri)
        cap_nhat()

    def dat_lai():
        trang_thai.update({"size":0,"duong":2,"da":2})
        trang_thai["topping"].clear()
        cap_nhat()

    def them_vao_gio():
        do_uong_da_chon = {**do_uong,
                           "size":DANH_SACH_SIZE[trang_thai["size"]][0],
                           "duong":DANH_SACH_MUC[trang_thai["duong"]],
                           "da":DANH_SACH_MUC[trang_thai["da"]],
                           "topping":ten_topping_da_chon(),
                           "don_gia":tinh_tong()}
        if them_do_uong is not None:
            them_do_uong(do_uong_da_chon) #gửi sang file logic/thanh toán
        man_hinh_tuy_chon.destroy()

    for i,nut in enumerate(nut_size):
        nut.configure(command=lambda i=i: chon_thuoc_tinh("size",i))
    for i,nut in enumerate(nut_duong):
        nut.configure(command=lambda i=i: chon_thuoc_tinh("duong",i))
    for i,nut in enumerate(nut_da):
        nut.configure(command=lambda i=i: chon_thuoc_tinh("da",i))
    for i,nut in enumerate(nut_topping):
        nut.configure(command=lambda i=i: bat_tat_topping(i))
    them_gio_button.configure(command=them_vao_gio)
    dat_lai_button.configure(command=dat_lai)
    cap_nhat()

    #khóa màn hình chính khi mở màn hình tùy chọn
    man_hinh_tuy_chon.wait_visibility()
    man_hinh_tuy_chon.grab_set()
    return man_hinh_tuy_chon