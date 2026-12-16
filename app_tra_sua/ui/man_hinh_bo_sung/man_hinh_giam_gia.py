import tkinter as tk
import customtkinter as ctk

MAU_CHINH = "#8A4318"
GOI_Y_PHAN_TRAM = (5,10,15,20)
GOI_Y_SO_TIEN = (5000,10000,20000,50000)

def dinh_dang_tien(so_tien):
    return f"{so_tien:,.0f}".replace(",",".") + "đ"

def tinh_so_tien_giam(tam_tinh,giam_gia):
    #giam_gia: None hoặc {"loai":"phan_tram"|"so_tien","gia_tri":int}; trả về số tiền được giảm (không vượt quá tạm tính)
    if not giam_gia or tam_tinh <= 0:
        return 0
    if giam_gia["loai"] == "phan_tram":
        so_giam = round(tam_tinh * giam_gia["gia_tri"] / 100)
    else:
        so_giam = giam_gia["gia_tri"]
    return max(0,min(so_giam,tam_tinh))

def to_mau_nut(nut,dang_chon):
    if dang_chon:
        nut.configure(fg_color=MAU_CHINH,hover_color=MAU_CHINH,border_color=MAU_CHINH,text_color="#FFFFFF")
    else:
        nut.configure(fg_color="#FFFFFF",hover_color="#F5EBDC",border_color="#C9B296",text_color="#2E1F15")

def hien_thi_dong_tien(cha,ten,row,mau_chu="#2E1F15"):
    ctk.CTkLabel(cha,text=ten,text_color="#7A6A5A",font=("arial",12)).grid(row=row,column=0,sticky="w",pady=3)
    gia_tri_label = ctk.CTkLabel(cha,text="",text_color=mau_chu,font=("arial",13,"bold"))
    gia_tri_label.grid(row=row,column=1,sticky="e",pady=3)
    return gia_tri_label

def hien_thi_man_hinh_giam_gia(cha:ctk.CTkFrame,tam_tinh:int,giam_gia_hien_tai=None,ap_dung_giam_gia=None):
    #tam_tinh: tổng tiền trước khi giảm
    #giam_gia_hien_tai: giảm giá đang áp dụng {"loai":...,"gia_tri":...} hoặc None
    #ap_dung_giam_gia: hàm callback nhận {"loai":"phan_tram"|"so_tien","gia_tri":int}, hoặc None khi xóa giảm giá
    man_hinh_giam_gia = ctk.CTkToplevel(cha)
    man_hinh_giam_gia.title("Giảm giá")
    man_hinh_giam_gia.geometry("820x520")
    man_hinh_giam_gia.resizable(False,False)
    man_hinh_giam_gia.rowconfigure(0,weight=1,uniform="hang")
    man_hinh_giam_gia.columnconfigure(0,weight=1,uniform="cot")

    #TODO(chia thành 2 cột)
    giam_gia_frame = ctk.CTkFrame(man_hinh_giam_gia,fg_color="#FFFFFF",bg_color="#FFFFFF")
    giam_gia_frame.rowconfigure(0,weight=1,uniform="hang")
    giam_gia_frame.columnconfigure(0,weight=7,uniform="cot")
    giam_gia_frame.columnconfigure(1,weight=3,uniform="cot")
    giam_gia_frame.grid(row=0,column=0,sticky="nsew")

    #frame trái: chọn kiểu giảm + nhập giá trị
    trai_frame = ctk.CTkFrame(giam_gia_frame,fg_color="#F5EBDC",bg_color="#FFFFFF")
    trai_frame.columnconfigure(0,weight=1)
    trai_frame.rowconfigure(0,weight=1,uniform="hang")
    trai_frame.rowconfigure(1,weight=2,uniform="hang")
    trai_frame.rowconfigure(2,weight=7,uniform="hang")
    trai_frame.grid(row=0,column=0,sticky="nsew")
    ctk.CTkLabel(trai_frame,text="Chọn kiểu giảm giá",text_color="#2E1F15",font=("arial",17,"bold")).grid(row=0,column=0,sticky="sw",padx=20)

    kieu_frame = ctk.CTkFrame(trai_frame,fg_color="#F5EBDC")
    kieu_frame.columnconfigure(0,weight=1,uniform="cot")
    kieu_frame.columnconfigure(1,weight=1,uniform="cot")
    kieu_frame.rowconfigure(0,weight=1)
    kieu_frame.grid(row=1,column=0,sticky="nsew",padx=15,pady=8)
    phan_tram_button = ctk.CTkButton(kieu_frame,text="％  Theo phần trăm",height=60,corner_radius=18,border_width=2,font=("arial",15,"bold"))
    phan_tram_button.grid(row=0,column=0,sticky="nsew",padx=(5,6))
    so_tien_button = ctk.CTkButton(kieu_frame,text="đ  Theo số tiền",height=60,corner_radius=18,border_width=2,font=("arial",15,"bold"))
    so_tien_button.grid(row=0,column=1,sticky="nsew",padx=(6,5))

    nhap_frame = ctk.CTkFrame(trai_frame,fg_color="#FFFFFF",border_color="#C9B296",border_width=1,corner_radius=15)
    nhap_frame.columnconfigure(0,weight=1)
    nhap_frame.grid(row=2,column=0,sticky="nsew",padx=20,pady=(0,20))
    nhap_trong = ctk.CTkFrame(nhap_frame,fg_color="#FFFFFF")
    nhap_trong.pack(expand=True,fill="x",padx=40)
    nhap_trong.columnconfigure(0,weight=1)
    ctk.CTkLabel(nhap_trong,text="Giá trị giảm",text_color="#7A6A5A",font=("arial",12)).grid(row=0,column=0,sticky="w")
    gia_tri_giam = tk.StringVar()
    gia_tri_entry = ctk.CTkEntry(nhap_trong,textvariable=gia_tri_giam,height=48,corner_radius=24,justify="right",
                    font=("arial",20,"bold"),text_color="#2E1F15",border_color="#C9B296",fg_color="#F5EBDC",
                    placeholder_text_color="#7A6A5A")
    gia_tri_entry.grid(row=1,column=0,sticky="ew",pady=(4,10))
    don_vi_label = ctk.CTkLabel(nhap_trong,text="%",text_color=MAU_CHINH,font=("arial",18,"bold"),width=30)
    don_vi_label.grid(row=1,column=1,padx=(8,0))
    ctk.CTkLabel(nhap_trong,text="Chọn nhanh",text_color="#7A6A5A",font=("arial",12)).grid(row=2,column=0,sticky="w")
    goi_y_frame = ctk.CTkFrame(nhap_trong,fg_color="#FFFFFF")
    goi_y_frame.grid(row=3,column=0,sticky="w",pady=(4,0))

    #frame phải: tạm tính, giảm, thành tiền + nút hành động
    phai_frame = ctk.CTkFrame(giam_gia_frame,fg_color="#FFFFFF",bg_color="#FFFFFF")
    phai_frame.columnconfigure(0,weight=1)
    phai_frame.rowconfigure(1,weight=1)
    phai_frame.grid(row=0,column=1,sticky="nsew")
    ctk.CTkLabel(phai_frame,text="Giảm giá đơn hàng",text_color="#2E1F15",font=("arial",17,"bold")).grid(row=0,column=0,sticky="w",padx=20,pady=(20,0))

    tong_frame = ctk.CTkFrame(phai_frame,fg_color="#FFFFFF")
    tong_frame.columnconfigure(0,weight=1)
    tong_frame.columnconfigure(1,weight=1)
    tong_frame.grid(row=1,column=0,sticky="new",padx=20,pady=(14,0))
    ctk.CTkFrame(tong_frame,height=1,fg_color="#E8DCCB").grid(row=0,column=0,columnspan=2,sticky="ew",pady=(0,8))
    tam_tinh_label = hien_thi_dong_tien(tong_frame,"Tạm tính",1)
    giam_label = hien_thi_dong_tien(tong_frame,"Giảm giá",2,"#3F7D4E")
    ctk.CTkFrame(tong_frame,height=1,fg_color="#E8DCCB").grid(row=3,column=0,columnspan=2,sticky="ew",pady=8)
    ctk.CTkLabel(tong_frame,text="Thành tiền",text_color="#7A6A5A",font=("arial",12)).grid(row=4,column=0,sticky="w")
    thanh_tien_label = ctk.CTkLabel(tong_frame,text="",text_color="#2E1F15",font=("arial",22,"bold"))
    thanh_tien_label.grid(row=4,column=1,sticky="e")
    loi_label = ctk.CTkLabel(tong_frame,text="",text_color="#B3261E",font=("arial",12),wraplength=190,justify="left")
    loi_label.grid(row=5,column=0,columnspan=2,sticky="w",pady=(10,0))

    nut_frame = ctk.CTkFrame(phai_frame,fg_color="#FFFFFF")
    nut_frame.columnconfigure(0,weight=1)
    nut_frame.grid(row=2,column=0,sticky="sew",padx=20,pady=(0,20))
    ap_dung_button = ctk.CTkButton(nut_frame,text="Áp dụng giảm giá",height=40,corner_radius=10,
                    fg_color=MAU_CHINH,hover_color="#7F3B17",text_color="#FFFFFF",font=("arial",13,"bold"))
    ap_dung_button.grid(row=0,column=0,sticky="ew",pady=(0,8))
    xoa_button = ctk.CTkButton(nut_frame,text="Xóa giảm giá",height=36,corner_radius=10,
                    fg_color="#FFFFFF",hover_color="#F5EBDC",border_color="#C9B296",border_width=1,
                    text_color="#2E1F15",font=("arial",12,"bold"))
    xoa_button.grid(row=1,column=0,sticky="ew",pady=(0,8))
    quay_lai_button = ctk.CTkButton(nut_frame,text="Quay lại",height=36,corner_radius=10,
                    fg_color="#FFFFFF",hover_color="#F5EBDC",border_color="#C9B296",border_width=1,
                    text_color="#2E1F15",font=("arial",12,"bold"))
    quay_lai_button.grid(row=2,column=0,sticky="ew")

    #xử lý
    trang_thai = {"loai":"phan_tram","dang_nhap":False}

    def so_nhap():
        chu_so = "".join(ky_tu for ky_tu in gia_tri_giam.get() if ky_tu.isdigit())
        return int(chu_so) if chu_so else 0

    def cap_nhat():
        so = so_nhap()
        loi = ""
        if trang_thai["loai"] == "phan_tram" and so > 100:
            loi = "Phần trăm giảm tối đa là 100%."
        elif trang_thai["loai"] == "so_tien" and so > tam_tinh:
            loi = "Số tiền giảm không được lớn hơn tạm tính."
        so_giam = 0 if loi else tinh_so_tien_giam(tam_tinh,{"loai":trang_thai["loai"],"gia_tri":so})
        tam_tinh_label.configure(text=dinh_dang_tien(tam_tinh))
        giam_label.configure(text="-" + dinh_dang_tien(so_giam) if so_giam else dinh_dang_tien(0))
        thanh_tien_label.configure(text=dinh_dang_tien(tam_tinh - so_giam))
        loi_label.configure(text=loi)
        ap_dung_button.configure(state="normal" if so > 0 and not loi else "disabled")

    def khi_nhap(*_):
        if trang_thai["dang_nhap"]:
            return
        trang_thai["dang_nhap"] = True
        so = so_nhap()
        if trang_thai["loai"] == "so_tien":
            gia_tri_giam.set(f"{so:,}".replace(",",".") if so else "") #thêm dấu chấm ngăn cách hàng nghìn
        else:
            gia_tri_giam.set(str(so) if so else "")
        trang_thai["dang_nhap"] = False
        cap_nhat()
    gia_tri_giam.trace_add("write",khi_nhap)

    def chon_kieu(loai,gia_tri_ban_dau=""):
        trang_thai["loai"] = loai
        to_mau_nut(phan_tram_button,loai == "phan_tram")
        to_mau_nut(so_tien_button,loai == "so_tien")
        don_vi_label.configure(text="%" if loai == "phan_tram" else "đ")
        gia_tri_entry.configure(placeholder_text="Nhập % giảm" if loai == "phan_tram" else "Nhập số tiền giảm")
        for nut in goi_y_frame.winfo_children():
            nut.destroy()
        danh_sach_goi_y = GOI_Y_PHAN_TRAM if loai == "phan_tram" else GOI_Y_SO_TIEN
        for cot,gia_tri in enumerate(danh_sach_goi_y):
            nhan = f"{gia_tri}%" if loai == "phan_tram" else f"{gia_tri:,}".replace(",",".")
            ctk.CTkButton(goi_y_frame,text=nhan,width=78,height=32,corner_radius=16,fg_color="#FFFFFF",hover_color="#F5EBDC",
                          border_color="#C9B296",border_width=1,text_color="#2E1F15",font=("arial",12),
                          command=lambda gia_tri=gia_tri: gia_tri_giam.set(str(gia_tri))).grid(row=0,column=cot,padx=(0,6))
        gia_tri_giam.set(str(gia_tri_ban_dau) if gia_tri_ban_dau else "")
        cap_nhat()

    def ap_dung():
        if ap_dung_giam_gia is not None:
            ap_dung_giam_gia({"loai":trang_thai["loai"],"gia_tri":so_nhap()}) #gửi sang file thanh toán
        man_hinh_giam_gia.destroy()

    def xoa_giam_gia():
        if ap_dung_giam_gia is not None:
            ap_dung_giam_gia(None)
        man_hinh_giam_gia.destroy()

    phan_tram_button.configure(command=lambda: chon_kieu("phan_tram"))
    so_tien_button.configure(command=lambda: chon_kieu("so_tien"))
    ap_dung_button.configure(command=ap_dung)
    xoa_button.configure(command=xoa_giam_gia,state="normal" if giam_gia_hien_tai else "disabled")
    quay_lai_button.configure(command=man_hinh_giam_gia.destroy)

    #khôi phục giảm giá đang áp dụng (nếu có)
    if giam_gia_hien_tai:
        chon_kieu(giam_gia_hien_tai["loai"],giam_gia_hien_tai["gia_tri"])
    else:
        chon_kieu("phan_tram")

    #khóa màn hình chính khi mở màn hình giảm giá
    man_hinh_giam_gia.wait_visibility()
    man_hinh_giam_gia.grab_set()
