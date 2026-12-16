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

#CẤU TRÚC NHÓM THUỘC TÍNH CỦA MỘT ĐỒ UỐNG (lấy từ database bằng lay_thuoc_tinh_do_uong, truyền vào do_uong["nhom_thuoc_tinh"])
#  khoa     : tên key trả về khi lưu tùy chọn, không được trùng nhau (bắt buộc)
#  ten      : tiêu đề nhóm hiển thị bên trái (bắt buộc)
#  lua_chon : danh sách lựa chọn (bắt buộc). Mỗi phần tử là chuỗi hoặc {"ten":...,"gia":phụ thu,"ngan":tên ngắn ở khung phải}
#  nhan     : tên hiển thị ở khung phải (mặc định = ten)
#  loai     : "chon_mot" (mặc định) hoặc "chon_nhieu"
#  mac_dinh : vị trí chọn sẵn (chon_mot, mặc định 0) hoặc danh sách vị trí (chon_nhieu, mặc định không chọn)
#  hien_gia : hiện giá phụ thu dưới tên nút (mặc định: hiện nếu có lựa chọn phụ thu > 0)
#  kieu     : "lon" | "nho" | "luoi" (mặc định tự chọn theo loai và hien_gia)
#  so_cot   : số nút trên một hàng (mặc định theo kieu)

def dinh_dang_tien(so_tien):
    return f"{so_tien:,.0f}".replace(",",".") + "đ"

def to_mau_nut(nut,dang_chon):
    if dang_chon:
        nut.configure(fg_color=MAU_CHINH,hover_color=MAU_CHINH,border_color=MAU_CHINH,text_color="#FFFFFF")
    else:
        nut.configure(fg_color="#FFFFFF",hover_color="#F5EBDC",border_color="#C9B296",text_color="#2E1F15")

def chuan_hoa_thuoc_tinh(thuoc_tinh_ds):
    #đưa dữ liệu thuộc tính về dạng đầy đủ, điền giá trị mặc định cho các trường không có
    ket_qua = []
    for thuoc_tinh in thuoc_tinh_ds:
        lua_chon = []
        for muc in thuoc_tinh["lua_chon"]:
            if isinstance(muc,str):
                muc = {"ten":muc}
            lua_chon.append({"ten":muc["ten"],"ngan":muc.get("ngan",muc["ten"]),"gia":muc.get("gia",0)})
        if not lua_chon: #không có lựa chọn thì bỏ qua nhóm này
            continue
        loai = thuoc_tinh.get("loai","chon_mot")
        hien_gia = thuoc_tinh.get("hien_gia",any(lc["gia"] > 0 for lc in lua_chon))
        kieu = thuoc_tinh.get("kieu","luoi" if loai == "chon_nhieu" else ("lon" if hien_gia else "nho"))
        so_cot = thuoc_tinh.get("so_cot",min({"lon":3,"nho":5,"luoi":3}[kieu],len(lua_chon)))
        if loai == "chon_nhieu":
            mac_dinh = {i for i in thuoc_tinh.get("mac_dinh",[]) if 0 <= i < len(lua_chon)}
        else:
            mac_dinh = min(max(thuoc_tinh.get("mac_dinh",0),0),len(lua_chon) - 1)
        ket_qua.append({"khoa":thuoc_tinh["khoa"],"ten":thuoc_tinh["ten"],
                        "nhan":thuoc_tinh.get("nhan",thuoc_tinh["ten"]),"loai":loai,
                        "lua_chon":lua_chon,"hien_gia":hien_gia,"kieu":kieu,
                        "so_cot":so_cot,"mac_dinh":mac_dinh})
    return ket_qua

def hien_thi_muc_thuoc_tinh(cha,row,thuoc_tinh):
    #dựng một nhóm thuộc tính (tiêu đề + các nút) vào hàng row của cha, trả về danh sách nút theo thứ tự lựa chọn
    lua_chon = thuoc_tinh["lua_chon"]
    so_cot = thuoc_tinh["so_cot"]
    so_hang = -(-len(lua_chon) // so_cot)
    muc_frame = ctk.CTkFrame(cha,fg_color="#F5EBDC")
    muc_frame.rowconfigure(0,weight=3,uniform="hang")
    for hang in range(so_hang):
        muc_frame.rowconfigure(hang + 1,weight=7,uniform="hang")
    for cot in range(so_cot):
        muc_frame.columnconfigure(cot,weight=1,uniform="cot")
    muc_frame.grid(row=row,column=0,sticky="nsew")

    #label tiêu đề nhóm
    tieu_de_label = ctk.CTkLabel(muc_frame,text=thuoc_tinh["ten"],text_color="#2E1F15",font=("arial",15,"bold"))
    tieu_de_label.grid(row=0,column=0,sticky="sw",padx=(20,0))
    if thuoc_tinh["loai"] == "chon_nhieu":
        chon_nhieu_label = ctk.CTkLabel(muc_frame,text="Chọn nhiều",text_color="#7A6A5A",font=("arial",12))
        chon_nhieu_label.grid(row=0,column=so_cot - 1,sticky="se",padx=(0,20))

    #các nút lựa chọn
    danh_sach_nut = []
    for i,lc in enumerate(lua_chon):
        hang,cot = divmod(i,so_cot)
        text = f"{lc['ten']}\n+{dinh_dang_tien(lc['gia'])}" if thuoc_tinh["hien_gia"] else lc["ten"]
        if thuoc_tinh["kieu"] == "luoi":
            nut = hien_thi_topping_button(muc_frame,text,hang + 1,cot)
        else:
            ham_tao_nut = hien_thi_size_button if thuoc_tinh["kieu"] == "lon" else hien_thi_luong_duong_button
            nut = ham_tao_nut(muc_frame,text=text,row=hang + 1,column=cot,
                              padx_trai=20 if cot == 0 else 5,padx_phai=20 if cot == so_cot - 1 else 5)
        danh_sach_nut.append(nut)
    return danh_sach_nut

def hien_thi_man_hinh_tuy_chon(cha:ctk.CTkFrame,do_uong:dict,them_do_uong=None):
    #do_uong: {"ten":..., "gia":giá gốc, "nhom_thuoc_tinh":[...], "da_chon":{khoa:giá trị đã chọn trước đó}} của ĐÚNG đồ uống được bấm
    #them_do_uong: hàm callback nhận dict {**do_uong, "thuoc_tinh":{khoa:giá trị đã chọn}, "don_gia":giá sau khi cộng phụ thu}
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

    #frame trái(số hàng tạo theo thuộc tính của đồ uống)
    trai_frame = ctk.CTkFrame(tuy_chon_frame,fg_color="#F5EBDC",bg_color="#FFFFFF")
    trai_frame.columnconfigure(0,weight=1,uniform="cot")
    trai_frame.grid(row=0,column=0,sticky="nsew")

    #các nhóm thuộc tính riêng của đồ uống này
    thuoc_tinh_ds = chuan_hoa_thuoc_tinh(do_uong.get("nhom_thuoc_tinh",[]))
    nut_theo_khoa = {}
    tong_trong_so = 0
    for hang,thuoc_tinh in enumerate(thuoc_tinh_ds):
        trong_so = 3 if thuoc_tinh["kieu"] == "luoi" else 1
        trai_frame.rowconfigure(hang,weight=trong_so,uniform="hang")
        tong_trong_so += trong_so
        nut_theo_khoa[thuoc_tinh["khoa"]] = hien_thi_muc_thuoc_tinh(trai_frame,hang,thuoc_tinh)
    if tong_trong_so < 6: #chừa khoảng trống phía dưới để các nhóm không bị kéo giãn
        trai_frame.rowconfigure(len(thuoc_tinh_ds),weight=6 - tong_trong_so,uniform="hang")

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
    nhan_gia_tri = {} #nhãn giá trị đang chọn của từng thuộc tính
    for hang,thuoc_tinh in enumerate(thuoc_tinh_ds):
        nhan_gia_tri[thuoc_tinh["khoa"]] = hien_thi_dong_thong_tin(thong_tin_frame,thuoc_tinh["nhan"],"",hang + 1)
        nhan_gia_tri[thuoc_tinh["khoa"]].configure(wraplength=110,justify="right")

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
 

    #xử lý chọn thuộc tính (trạng thái mặc định lấy từ "mac_dinh" của từng thuộc tính)
    def trang_thai_mac_dinh():
        return {tt["khoa"]:(set(tt["mac_dinh"]) if tt["loai"] == "chon_nhieu" else tt["mac_dinh"])
                for tt in thuoc_tinh_ds}

    #khôi phục lựa chọn đã lưu trước đó (nếu có), phần chưa có thì dùng mặc định
    da_chon_truoc = do_uong.get("da_chon") or {}

    def trang_thai_ban_dau():
        trang_thai_moi = trang_thai_mac_dinh()
        for tt in thuoc_tinh_ds:
            gia_tri = da_chon_truoc.get(tt["khoa"])
            danh_sach_ngan = [lc["ngan"] for lc in tt["lua_chon"]]
            if tt["loai"] == "chon_nhieu":
                if isinstance(gia_tri,(list,tuple,set)):
                    trang_thai_moi[tt["khoa"]] = {i for i,ngan in enumerate(danh_sach_ngan) if ngan in gia_tri}
            elif gia_tri in danh_sach_ngan:
                trang_thai_moi[tt["khoa"]] = danh_sach_ngan.index(gia_tri)
        return trang_thai_moi

    trang_thai = trang_thai_ban_dau()

    def tinh_tong():
        tong = do_uong["gia"]
        for tt in thuoc_tinh_ds:
            chon = trang_thai[tt["khoa"]]
            if tt["loai"] == "chon_nhieu":
                tong += sum(tt["lua_chon"][i]["gia"] for i in chon)
            else:
                tong += tt["lua_chon"][chon]["gia"]
        return tong

    def gia_tri_da_chon(tt):
        chon = trang_thai[tt["khoa"]]
        if tt["loai"] == "chon_nhieu":
            return [tt["lua_chon"][i]["ngan"] for i in sorted(chon)]
        return tt["lua_chon"][chon]["ngan"]

    def cap_nhat():
        for tt in thuoc_tinh_ds:
            chon = trang_thai[tt["khoa"]]
            for i,nut in enumerate(nut_theo_khoa[tt["khoa"]]):
                to_mau_nut(nut,(i in chon) if tt["loai"] == "chon_nhieu" else (i == chon))
            gia_tri = gia_tri_da_chon(tt)
            if tt["loai"] == "chon_nhieu":
                gia_tri = ", ".join(gia_tri) if gia_tri else "Không"
            nhan_gia_tri[tt["khoa"]].configure(text=gia_tri)
        tong_cong_gia_tri.configure(text=dinh_dang_tien(tinh_tong()))

    def chon_thuoc_tinh(tt,vi_tri):
        if tt["loai"] == "chon_nhieu": #chọn nhiều: bấm lần nữa để bỏ chọn
            if vi_tri in trang_thai[tt["khoa"]]:
                trang_thai[tt["khoa"]].discard(vi_tri)
            else:
                trang_thai[tt["khoa"]].add(vi_tri)
        else:
            trang_thai[tt["khoa"]] = vi_tri
        cap_nhat()

    def dat_lai():
        trang_thai.clear()
        trang_thai.update(trang_thai_mac_dinh())
        cap_nhat()

    def them_vao_gio():
        do_uong_da_chon = {k:v for k,v in do_uong.items() if k not in ("nhom_thuoc_tinh","da_chon")}
        do_uong_da_chon["thuoc_tinh"] = {tt["khoa"]:gia_tri_da_chon(tt) for tt in thuoc_tinh_ds}
        do_uong_da_chon["don_gia"] = tinh_tong()
        if them_do_uong is not None:
            them_do_uong(do_uong_da_chon) #gửi sang file logic/thanh toán
        man_hinh_tuy_chon.destroy()

    for tt in thuoc_tinh_ds:
        for i,nut in enumerate(nut_theo_khoa[tt["khoa"]]):
            nut.configure(command=lambda tt=tt,i=i: chon_thuoc_tinh(tt,i))
    them_gio_button.configure(command=them_vao_gio)
    dat_lai_button.configure(command=dat_lai)
    cap_nhat()

    #khóa màn hình chính khi mở màn hình tùy chọn
    man_hinh_tuy_chon.wait_visibility()
    man_hinh_tuy_chon.grab_set()
    return man_hinh_tuy_chon