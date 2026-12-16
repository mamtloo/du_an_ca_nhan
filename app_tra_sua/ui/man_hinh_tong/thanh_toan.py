import tkinter as tk
import customtkinter as ctk

MAU_CHINH = "#8A4318"

QR_PNG_B64 = (
    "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"
    "/wOkHl3mm7wnJAAAAABJRU5ErkJggg=="
)


def dinh_dang_tien(so_tien):
    return f"{so_tien:,.0f}".replace(",",".") + "đ"

def to_mau_nut_hinh_thuc(nut,dang_chon):
    if dang_chon:
        nut.configure(fg_color=MAU_CHINH,hover_color=MAU_CHINH,border_color=MAU_CHINH,text_color="#FFFFFF")
    else:
        nut.configure(fg_color="#FFFFFF",hover_color="#F5EBDC",border_color="#C9B296",text_color="#2E1F15")

def hien_thi_hinh_minh_hoa_tien(cha):
    #hình minh họa tiền mặt (vẽ bằng canvas, không cần file ảnh)
    canvas = tk.Canvas(cha,width=160,height=100,bg="#F5EBDC",highlightthickness=0)
    canvas.create_polygon(10,16, 150,16, 150,84, 10,84, fill="#E8C9A8",outline=MAU_CHINH,width=3)
    canvas.create_oval(55,30,105,70,fill="#FFFAF4",outline=MAU_CHINH,width=3)
    canvas.create_text(80,50,text="đ",fill=MAU_CHINH,font=("arial",18,"bold"))
    for x,y in ((28,32),(132,68)):
        canvas.create_oval(x-4,y-4,x+4,y+4,fill=MAU_CHINH,outline=MAU_CHINH)
    return canvas

def hien_thi_man_hinh_thanh_toan(cha:ctk.CTkFrame,danh_sach_mon:list,tong_tien:int,khi_hoan_tat=None):
    #danh_sach_mon: [{"ten":..., "so_luong":int, "thanh_tien":int}] các món đang có trong đơn
    #tong_tien: tổng tiền cần thanh toán
    #khi_hoan_tat: hàm callback nhận (hinh_thuc, so_tien_khach_dua), hinh_thuc là "chuyen_khoan" hoặc "tien_mat"
    man_hinh_thanh_toan = ctk.CTkToplevel(cha)
    man_hinh_thanh_toan.title("Thanh toán")
    man_hinh_thanh_toan.geometry("900x600")
    man_hinh_thanh_toan.resizable(False,False)
    man_hinh_thanh_toan.rowconfigure(0,weight=1,uniform="hang")
    man_hinh_thanh_toan.columnconfigure(0,weight=1,uniform="cot")

    #TODO(chia thành 2 cột)
    thanh_toan_frame = ctk.CTkFrame(man_hinh_thanh_toan,fg_color="#FFFFFF",bg_color="#FFFFFF")
    thanh_toan_frame.rowconfigure(0,weight=1,uniform="hang")
    thanh_toan_frame.columnconfigure(0,weight=7,uniform="cot")
    thanh_toan_frame.columnconfigure(1,weight=3,uniform="cot")
    thanh_toan_frame.grid(row=0,column=0,sticky="nsew")

    #frame trái: chọn hình thức + nội dung theo hình thức
    trai_frame = ctk.CTkFrame(thanh_toan_frame,fg_color="#F5EBDC",bg_color="#FFFFFF")
    trai_frame.columnconfigure(0,weight=1,uniform="cot")
    trai_frame.rowconfigure(0,weight=1,uniform="hang")
    trai_frame.rowconfigure(1,weight=2,uniform="hang")
    trai_frame.rowconfigure(2,weight=7,uniform="hang")
    trai_frame.grid(row=0,column=0,sticky="nsew")

    ctk.CTkLabel(trai_frame,text="Chọn hình thức thanh toán",text_color="#2E1F15",font=("arial",17,"bold")).grid(row=0,column=0,sticky="sw",padx=20)

    hinh_thuc_frame = ctk.CTkFrame(trai_frame,fg_color="#F5EBDC")
    hinh_thuc_frame.columnconfigure(0,weight=1,uniform="cot")
    hinh_thuc_frame.columnconfigure(1,weight=1,uniform="cot")
    hinh_thuc_frame.rowconfigure(0,weight=1)
    hinh_thuc_frame.grid(row=1,column=0,sticky="nsew",padx=15,pady=8)

    chuyen_khoan_button = ctk.CTkButton(hinh_thuc_frame,text="🏦  Chuyển khoản",height=70,corner_radius=18,
                    border_width=2,font=("arial",15,"bold"))
    chuyen_khoan_button.grid(row=0,column=0,sticky="nsew",padx=(5,6))
    tien_mat_button = ctk.CTkButton(hinh_thuc_frame,text="💵  Tiền mặt",height=70,corner_radius=18,
                    border_width=2,font=("arial",15,"bold"))
    tien_mat_button.grid(row=0,column=1,sticky="nsew",padx=(6,5))

    #khung nội dung: 3 trạng thái nằm chồng cùng một ô, chỉ hiện một cái
    noi_dung_frame = ctk.CTkFrame(trai_frame,fg_color="#FFFFFF",border_color="#C9B296",border_width=1,corner_radius=15)
    noi_dung_frame.columnconfigure(0,weight=1)
    noi_dung_frame.rowconfigure(0,weight=1)
    noi_dung_frame.grid(row=2,column=0,sticky="nsew",padx=20,pady=(0,20))

    trong_frame = ctk.CTkFrame(noi_dung_frame,fg_color="#FFFFFF")
    ctk.CTkLabel(trong_frame,text="Chọn chuyển khoản hoặc tiền mặt để tiếp tục",text_color="#7A6A5A",font=("arial",13)).place(relx=0.5,rely=0.5,anchor="center")

    #chuyển khoản: hiện mã QR
    chuyen_khoan_frame = ctk.CTkFrame(noi_dung_frame,fg_color="#FFFFFF")
    chuyen_khoan_frame.columnconfigure(0,weight=1)
    anh_qr = tk.PhotoImage(data=QR_PNG_B64) #dùng tk.PhotoImage nên không cần cài thêm thư viện Pillow
    anh_qr_label = tk.Label(chuyen_khoan_frame,image=anh_qr,bg="#FFFFFF",bd=0)
    anh_qr_label.image = anh_qr #giữ tham chiếu để ảnh không bị xóa
    anh_qr_label.grid(row=0,column=0,pady=(12,4))
    ctk.CTkLabel(chuyen_khoan_frame,text=dinh_dang_tien(tong_tien),text_color="#2E1F15",font=("arial",20,"bold")).grid(row=1,column=0)
    ctk.CTkLabel(chuyen_khoan_frame,text="Mở app ngân hàng, quét mã và kiểm tra số tiền trước khi chuyển.",text_color="#7A6A5A",font=("arial",11)).grid(row=2,column=0)

    #tiền mặt: hình minh họa + nhập tiền khách đưa
    tien_mat_frame = ctk.CTkFrame(noi_dung_frame,fg_color="#FFFFFF")
    tien_mat_frame.columnconfigure(0,weight=1)
    hien_thi_hinh_minh_hoa_tien(tien_mat_frame).grid(row=0,column=0,pady=(18,8))
    khach_dua_frame = ctk.CTkFrame(tien_mat_frame,fg_color="#FFFFFF")
    khach_dua_frame.grid(row=1,column=0,padx=60,sticky="ew")
    khach_dua_frame.columnconfigure(0,weight=1)
    ctk.CTkLabel(khach_dua_frame,text="Tiền khách đưa",text_color="#7A6A5A",font=("arial",12)).grid(row=0,column=0,sticky="w")
    tien_khach_dua = tk.StringVar()
    tien_khach_dua_entry = ctk.CTkEntry(khach_dua_frame,textvariable=tien_khach_dua,height=40,corner_radius=20,
                    justify="right",font=("arial",16,"bold"),text_color="#2E1F15",border_color="#C9B296",
                    fg_color="#F5EBDC",placeholder_text="Nhập số tiền",placeholder_text_color="#7A6A5A")
    tien_khach_dua_entry.grid(row=1,column=0,sticky="ew",pady=(4,8))
    goi_y_frame = ctk.CTkFrame(khach_dua_frame,fg_color="#FFFFFF")
    goi_y_frame.grid(row=2,column=0,sticky="w",pady=(0,10))
    for cot,(nhan,so_tien) in enumerate((("Vừa đủ",tong_tien),("50.000",50000),("100.000",100000),("200.000",200000))):
        ctk.CTkButton(goi_y_frame,text=nhan,width=80,height=30,corner_radius=15,fg_color="#FFFFFF",hover_color="#F5EBDC",
                      border_color="#C9B296",border_width=1,text_color="#2E1F15",font=("arial",12),
                      command=lambda so_tien=so_tien: tien_khach_dua.set(str(so_tien))).grid(row=0,column=cot,padx=(0,6))
    tien_thua_frame = ctk.CTkFrame(khach_dua_frame,fg_color="#FFFFFF")
    tien_thua_frame.grid(row=3,column=0,sticky="ew")
    tien_thua_frame.columnconfigure(0,weight=1)
    tien_thua_nhan = ctk.CTkLabel(tien_thua_frame,text="Tiền thừa",text_color="#2E1F15",font=("arial",14,"bold"))
    tien_thua_nhan.grid(row=0,column=0,sticky="w")
    tien_thua_label = ctk.CTkLabel(tien_thua_frame,text=dinh_dang_tien(0),text_color="#3F7D4E",font=("arial",16,"bold"))
    tien_thua_label.grid(row=0,column=1,sticky="e")

    #frame phải: tóm tắt đơn + nút hành động
    phai_frame = ctk.CTkFrame(thanh_toan_frame,fg_color="#FFFFFF",bg_color="#FFFFFF")
    phai_frame.columnconfigure(0,weight=1)
    phai_frame.rowconfigure(1,weight=1)
    phai_frame.grid(row=0,column=1,sticky="nsew")

    ctk.CTkLabel(phai_frame,text="Đơn hiện tại",text_color="#7A6A5A",font=("arial",12)).grid(row=0,column=0,sticky="w",padx=20,pady=(20,4))
    mon_frame = ctk.CTkScrollableFrame(phai_frame,fg_color="#FFFFFF")
    mon_frame.columnconfigure(0,weight=1)
    mon_frame.grid(row=1,column=0,sticky="nsew",padx=8)
    for hang,mon in enumerate(danh_sach_mon):
        ctk.CTkLabel(mon_frame,text=f"{hang+1}. {mon['ten']}  x{mon['so_luong']}",text_color="#2E1F15",font=("arial",12,"bold"),
                     anchor="w",justify="left",wraplength=130).grid(row=hang,column=0,sticky="w",pady=3)
        ctk.CTkLabel(mon_frame,text=dinh_dang_tien(mon["thanh_tien"]),text_color="#2E1F15",font=("arial",12,"bold")).grid(row=hang,column=1,sticky="ne",pady=3)

    tong_cong_frame = ctk.CTkFrame(phai_frame,fg_color="#FFFFFF")
    tong_cong_frame.columnconfigure(0,weight=1)
    tong_cong_frame.columnconfigure(1,weight=1)
    tong_cong_frame.grid(row=2,column=0,sticky="sew",padx=20,pady=(0,20))
    ctk.CTkLabel(tong_cong_frame,text="Tổng tiền",text_color="#7A6A5A",font=("arial",12)).grid(row=0,column=0,sticky="sw")
    ctk.CTkLabel(tong_cong_frame,text=dinh_dang_tien(tong_tien),text_color="#2E1F15",font=("arial",22,"bold")).grid(row=0,column=1,sticky="se")
    trang_thai_label = ctk.CTkLabel(tong_cong_frame,text="",text_color="#3F7D4E",font=("arial",13,"bold"))
    trang_thai_label.grid(row=1,column=0,columnspan=2,pady=(6,0))
    xac_nhan_button = ctk.CTkButton(tong_cong_frame,text="Xác nhận thanh toán",height=40,corner_radius=10,
                    fg_color=MAU_CHINH,hover_color="#7F3B17",text_color="#FFFFFF",font=("arial",13,"bold"))
    xac_nhan_button.grid(row=2,column=0,columnspan=2,sticky="ew",pady=(8,8))
    quay_lai_button = ctk.CTkButton(tong_cong_frame,text="Quay lại",height=36,corner_radius=10,
                    fg_color="#FFFFFF",hover_color="#F5EBDC",border_color="#C9B296",border_width=1,
                    text_color="#2E1F15",font=("arial",12,"bold"))
    quay_lai_button.grid(row=3,column=0,columnspan=2,sticky="ew")

    #xử lý
    trang_thai = {"hinh_thuc":None,"dang_nhap":False,"da_xong":False}

    def so_khach_dua():
        chu_so = "".join(ky_tu for ky_tu in tien_khach_dua.get() if ky_tu.isdigit())
        return int(chu_so) if chu_so else 0

    def cap_nhat():
        khach_dua = so_khach_dua()
        thua = khach_dua - tong_tien
        tien_thua_nhan.configure(text="Tiền thừa" if thua >= 0 else "Còn thiếu")
        tien_thua_label.configure(text=dinh_dang_tien(abs(thua)),text_color="#3F7D4E" if thua >= 0 else "#B3261E")
        hop_le = (not trang_thai["da_xong"]) and (trang_thai["hinh_thuc"] == "chuyen_khoan" or (trang_thai["hinh_thuc"] == "tien_mat" and thua >= 0))
        xac_nhan_button.configure(state="normal" if hop_le else "disabled")

    def khi_nhap_tien(*_):
        if trang_thai["dang_nhap"]:
            return
        trang_thai["dang_nhap"] = True
        so = so_khach_dua()
        tien_khach_dua.set(f"{so:,}".replace(",",".") if so else "") #thêm dấu chấm ngăn cách hàng nghìn
        trang_thai["dang_nhap"] = False
        cap_nhat()
    tien_khach_dua.trace_add("write",khi_nhap_tien)

    def chon_hinh_thuc(hinh_thuc):
        trang_thai["hinh_thuc"] = hinh_thuc
        to_mau_nut_hinh_thuc(chuyen_khoan_button,hinh_thuc == "chuyen_khoan")
        to_mau_nut_hinh_thuc(tien_mat_button,hinh_thuc == "tien_mat")
        for khung in (trong_frame,chuyen_khoan_frame,tien_mat_frame):
            khung.grid_remove()
        khung_hien = {None:trong_frame,"chuyen_khoan":chuyen_khoan_frame,"tien_mat":tien_mat_frame}[hinh_thuc]
        khung_hien.grid(row=0,column=0,sticky="nsew")
        trang_thai_label.configure(text="")
        cap_nhat()

    def xac_nhan():
        trang_thai["da_xong"] = True
        xac_nhan_button.configure(state="disabled")
        trang_thai_label.configure(text="Đã nhận chuyển khoản" if trang_thai["hinh_thuc"] == "chuyen_khoan" else "Đã thu tiền mặt")
        if khi_hoan_tat is not None:
            khi_hoan_tat(trang_thai["hinh_thuc"],tong_tien if trang_thai["hinh_thuc"] == "chuyen_khoan" else so_khach_dua()) #gửi sang file logic/thanh toán
        man_hinh_thanh_toan.after(900,man_hinh_thanh_toan.destroy)

    chuyen_khoan_button.configure(command=lambda: chon_hinh_thuc("chuyen_khoan"))
    tien_mat_button.configure(command=lambda: chon_hinh_thuc("tien_mat"))
    xac_nhan_button.configure(command=xac_nhan)
    quay_lai_button.configure(command=man_hinh_thanh_toan.destroy)
    chon_hinh_thuc("chuyen_khoan") #mở lên là hiện QR chuyển khoản

    #khóa màn hình chính khi mở màn hình thanh toán
    man_hinh_thanh_toan.wait_visibility()
    man_hinh_thanh_toan.grab_set()