import customtkinter as ctk

MAU_CHINH = "#8A4318"
GIOI_HAN_KY_TU = 200
GOI_Y_GHI_CHU = ("Ít đá","Không đá","Ít đường","Không đường","Mang đi","Gọi tên khi xong","Thêm ống hút","Khách đang gấp")

def to_mau_nut(nut,dang_chon):
    if dang_chon:
        nut.configure(fg_color=MAU_CHINH,hover_color=MAU_CHINH,border_color=MAU_CHINH,text_color="#FFFFFF")
    else:
        nut.configure(fg_color="#FFFFFF",hover_color="#F5EBDC",border_color="#C9B296",text_color="#2E1F15")

def hien_thi_man_hinh_ghi_chu(cha:ctk.CTkFrame,ghi_chu_hien_tai="",luu_ghi_chu=None):
    #ghi_chu_hien_tai: nội dung ghi chú đang có của đơn hàng (chuỗi rỗng nếu chưa có)
    #luu_ghi_chu: hàm callback nhận chuỗi ghi chú, chuỗi rỗng khi xóa ghi chú
    man_hinh_ghi_chu = ctk.CTkToplevel(cha)
    man_hinh_ghi_chu.title("Ghi chú đơn hàng")
    man_hinh_ghi_chu.geometry("820x520")
    man_hinh_ghi_chu.resizable(False,False)
    man_hinh_ghi_chu.rowconfigure(0,weight=1,uniform="hang")
    man_hinh_ghi_chu.columnconfigure(0,weight=1,uniform="cot")

    #chia thành 2 cột
    ghi_chu_frame = ctk.CTkFrame(man_hinh_ghi_chu,fg_color="#FFFFFF",bg_color="#FFFFFF")
    ghi_chu_frame.rowconfigure(0,weight=1,uniform="hang")
    ghi_chu_frame.columnconfigure(0,weight=7,uniform="cot")
    ghi_chu_frame.columnconfigure(1,weight=3,uniform="cot")
    ghi_chu_frame.grid(row=0,column=0,sticky="nsew")

    #frame trái: soạn ghi chú + gợi ý nhanh
    trai_frame = ctk.CTkFrame(ghi_chu_frame,fg_color="#F5EBDC",bg_color="#FFFFFF")
    trai_frame.columnconfigure(0,weight=1)
    trai_frame.rowconfigure(0,weight=0)
    trai_frame.rowconfigure(1,weight=1) #ô soạn ghi chú giãn hết phần còn lại
    trai_frame.rowconfigure(2,weight=0)
    trai_frame.grid(row=0,column=0,sticky="nsew")
    ctk.CTkLabel(trai_frame,text="Viết ghi chú cho đơn hàng",text_color="#2E1F15",font=("arial",17,"bold")).grid(row=0,column=0,sticky="nw",padx=20,pady=(20,0))

    soan_frame = ctk.CTkFrame(trai_frame,fg_color="#FFFFFF",border_color="#C9B296",border_width=1,corner_radius=15)
    soan_frame.rowconfigure(1,weight=1)
    soan_frame.columnconfigure(0,weight=1)
    soan_frame.grid(row=1,column=0,sticky="nsew",padx=20,pady=(14,16))
    ctk.CTkLabel(soan_frame,text="📖  Nội dung ghi chú",text_color="#7A6A5A",font=("arial",12)).grid(row=0,column=0,sticky="w",padx=18,pady=(12,0))
    ghi_chu_textbox = ctk.CTkTextbox(soan_frame,fg_color="#FFFFFF",text_color="#2E1F15",font=("arial",16),wrap="word",
                    border_width=0,corner_radius=10)
    ghi_chu_textbox.grid(row=1,column=0,sticky="nsew",padx=12,pady=(2,12))
    #CTkTextbox không có placeholder nên dùng 1 label nằm đè lên, ẩn đi khi có chữ
    placeholder_label = ctk.CTkLabel(soan_frame,text="Ví dụ: ít đá, không đường, mang đi...",text_color="#B8A892",font=("arial",16))
    placeholder_label.place(x=24,y=44)
    placeholder_label.bind("<Button-1>",lambda _: ghi_chu_textbox.focus_set())

    goi_y_khung = ctk.CTkFrame(trai_frame,fg_color="#F5EBDC")
    goi_y_khung.columnconfigure(0,weight=1)
    goi_y_khung.grid(row=2,column=0,sticky="ew",padx=20,pady=(0,20))
    ctk.CTkLabel(goi_y_khung,text="Gợi ý nhanh (bấm lần nữa để bỏ chọn)",text_color="#7A6A5A",font=("arial",12)).grid(row=0,column=0,sticky="w")
    goi_y_frame = ctk.CTkFrame(goi_y_khung,fg_color="#F5EBDC")
    goi_y_frame.grid(row=1,column=0,sticky="ew",pady=(8,0))
    for cot in range(4):
        goi_y_frame.columnconfigure(cot,weight=1,uniform="cot_goi_y") #4 cột chia đều, vừa khít chiều ngang
    cac_nut_goi_y = []

    #frame phải: thông tin + nút hành động
    phai_frame = ctk.CTkFrame(ghi_chu_frame,fg_color="#FFFFFF",bg_color="#FFFFFF")
    phai_frame.columnconfigure(0,weight=1)
    phai_frame.rowconfigure(1,weight=1)
    phai_frame.grid(row=0,column=1,sticky="nsew")
    ctk.CTkLabel(phai_frame,text="Ghi chú đơn hàng",text_color="#2E1F15",font=("arial",17,"bold")).grid(row=0,column=0,sticky="w",padx=20,pady=(20,0))

    thong_tin_frame = ctk.CTkFrame(phai_frame,fg_color="#FFFFFF")
    thong_tin_frame.columnconfigure(0,weight=1)
    thong_tin_frame.columnconfigure(1,weight=1)
    thong_tin_frame.grid(row=1,column=0,sticky="new",padx=20,pady=(14,0))
    ctk.CTkFrame(thong_tin_frame,height=1,fg_color="#E8DCCB").grid(row=0,column=0,columnspan=2,sticky="ew",pady=(0,8))
    ctk.CTkLabel(thong_tin_frame,text="Số ký tự",text_color="#7A6A5A",font=("arial",12)).grid(row=1,column=0,sticky="w",pady=3)
    dem_label = ctk.CTkLabel(thong_tin_frame,text="",text_color="#2E1F15",font=("arial",13,"bold"))
    dem_label.grid(row=1,column=1,sticky="e",pady=3)
    ctk.CTkLabel(thong_tin_frame,text="Trạng thái",text_color="#7A6A5A",font=("arial",12)).grid(row=2,column=0,sticky="w",pady=3)
    trang_thai_label = ctk.CTkLabel(thong_tin_frame,text="",font=("arial",13,"bold"))
    trang_thai_label.grid(row=2,column=1,sticky="e",pady=3)
    ctk.CTkFrame(thong_tin_frame,height=1,fg_color="#E8DCCB").grid(row=3,column=0,columnspan=2,sticky="ew",pady=8)
    ctk.CTkLabel(thong_tin_frame,text="Ghi chú sẽ đi kèm đơn hàng để pha chế nắm rõ yêu cầu của khách.",text_color="#7A6A5A",
                    font=("arial",12),wraplength=190,justify="left").grid(row=4,column=0,columnspan=2,sticky="w")

    nut_frame = ctk.CTkFrame(phai_frame,fg_color="#FFFFFF")
    nut_frame.columnconfigure(0,weight=1)
    nut_frame.grid(row=2,column=0,sticky="sew",padx=20,pady=(0,20))
    luu_button = ctk.CTkButton(nut_frame,text="Lưu ghi chú",height=40,corner_radius=10,
                    fg_color=MAU_CHINH,hover_color="#7F3B17",text_color="#FFFFFF",font=("arial",13,"bold"))
    luu_button.grid(row=0,column=0,sticky="ew",pady=(0,8))
    xoa_button = ctk.CTkButton(nut_frame,text="Xóa ghi chú",height=36,corner_radius=10,
                    fg_color="#FFFFFF",hover_color="#F5EBDC",border_color="#C9B296",border_width=1,
                    text_color="#2E1F15",font=("arial",12,"bold"))
    xoa_button.grid(row=1,column=0,sticky="ew",pady=(0,8))
    quay_lai_button = ctk.CTkButton(nut_frame,text="Quay lại",height=36,corner_radius=10,
                    fg_color="#FFFFFF",hover_color="#F5EBDC",border_color="#C9B296",border_width=1,
                    text_color="#2E1F15",font=("arial",12,"bold"))
    quay_lai_button.grid(row=2,column=0,sticky="ew")

    #xử lý
    def doc_ghi_chu():
        return ghi_chu_textbox.get("1.0","end-1c")

    def cac_phan_ghi_chu():
        return [phan.strip() for phan in doc_ghi_chu().split(",") if phan.strip()]

    def cap_nhat(*_):
        if len(doc_ghi_chu()) > GIOI_HAN_KY_TU:
            ghi_chu_textbox.delete(f"1.0+{GIOI_HAN_KY_TU}c","end-1c") #cắt phần vượt giới hạn
        noi_dung = doc_ghi_chu()
        so_ky_tu = len(noi_dung)
        dem_label.configure(text=f"{so_ky_tu}/{GIOI_HAN_KY_TU}",text_color="#B3261E" if so_ky_tu >= GIOI_HAN_KY_TU else "#2E1F15")
        if noi_dung:
            placeholder_label.place_forget()
        else:
            placeholder_label.place(x=24,y=44)
        if noi_dung.strip():
            trang_thai_label.configure(text="Đang soạn",text_color=MAU_CHINH)
        else:
            trang_thai_label.configure(text="Chưa có ghi chú",text_color="#7A6A5A")
        luu_button.configure(state="normal" if noi_dung.strip() else "disabled")
        da_co = [phan.lower() for phan in cac_phan_ghi_chu()]
        for chu,nut in cac_nut_goi_y:
            to_mau_nut(nut,chu.lower() in da_co)

    def bam_goi_y(chu):
        cac_phan = cac_phan_ghi_chu()
        if chu.lower() in [phan.lower() for phan in cac_phan]:
            moi = ", ".join(phan for phan in cac_phan if phan.lower() != chu.lower()) #bấm lần nữa thì bỏ gợi ý
        else:
            noi_dung = doc_ghi_chu().rstrip()
            if not noi_dung:
                moi = chu
            elif noi_dung.endswith((",",";")):
                moi = f"{noi_dung} {chu}"
            else:
                moi = f"{noi_dung}, {chu}"
        if len(moi) > GIOI_HAN_KY_TU:
            return
        ghi_chu_textbox.delete("1.0","end")
        ghi_chu_textbox.insert("1.0",moi)
        ghi_chu_textbox.focus_set()
        cap_nhat()

    for cot,chu in enumerate(GOI_Y_GHI_CHU):
        nut = ctk.CTkButton(goi_y_frame,text=chu,width=10,height=36,corner_radius=18,border_width=1,font=("arial",12),
                        command=lambda chu=chu: bam_goi_y(chu))
        nut.grid(row=cot // 4,column=cot % 4,padx=(0,0 if cot % 4 == 3 else 8),pady=(0,8),sticky="ew")
        to_mau_nut(nut,False)
        cac_nut_goi_y.append((chu,nut))

    def luu():
        if luu_ghi_chu is not None:
            luu_ghi_chu(doc_ghi_chu().strip()) #gửi sang file thanh toán
        man_hinh_ghi_chu.destroy()

    def xoa_ghi_chu():
        if luu_ghi_chu is not None:
            luu_ghi_chu("")
        man_hinh_ghi_chu.destroy()

    ghi_chu_textbox.bind("<KeyRelease>",cap_nhat)
    luu_button.configure(command=luu)
    xoa_button.configure(command=xoa_ghi_chu,state="normal" if ghi_chu_hien_tai else "disabled")
    quay_lai_button.configure(command=man_hinh_ghi_chu.destroy)

    #khôi phục ghi chú đang có (nếu có)
    if ghi_chu_hien_tai:
        ghi_chu_textbox.insert("1.0",ghi_chu_hien_tai)
    cap_nhat()

    #khóa màn hình chính khi mở màn hình ghi chú
    man_hinh_ghi_chu.wait_visibility()
    man_hinh_ghi_chu.grab_set()
    man_hinh_ghi_chu.after(150,ghi_chu_textbox.focus_set)