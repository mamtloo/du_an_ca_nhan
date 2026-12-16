import customtkinter as ctk

MAU_CHINH = "#8A4318"

def dinh_dang_tien(so_tien):
    return f"{so_tien:,.0f}".replace(",",".") + "đ"

def tom_tat_mon(danh_sach_mon,toi_da=2):
    #vd: "Trà đào ×2  •  Cà phê sữa ×1  •  +3 món khác"
    cac_mon = [f"{mon['ten']} ×{mon['so_luong']}" for mon in danh_sach_mon[:toi_da]]
    con_lai = len(danh_sach_mon) - toi_da
    if con_lai > 0:
        cac_mon.append(f"+{con_lai} món khác")
    return "  •  ".join(cac_mon)

def hien_thi_dong_tien(cha,ten,row,mau_chu="#2E1F15"):
    ctk.CTkLabel(cha,text=ten,text_color="#7A6A5A",font=("arial",12)).grid(row=row,column=0,sticky="w",pady=3)
    gia_tri_label = ctk.CTkLabel(cha,text="",text_color=mau_chu,font=("arial",13,"bold"))
    gia_tri_label.grid(row=row,column=1,sticky="e",pady=3)
    return gia_tri_label

def hien_thi_man_hinh_danh_sach_cho(cha:ctk.CTkFrame,danh_sach_cho:list,lay_don_hien_tai=None,cho_don_hien_tai=None,goi_lai_don=None,xoa_don_cho=None):
    #danh_sach_cho: list các đơn đang chờ, mỗi đơn {"ma","gio","mon":[{"ten","so_luong","gia"}],"tong","ghi_chu","giam_gia"}
    #lay_don_hien_tai: hàm trả về {"so_coc":int,"tong":int} của đơn đang làm
    #cho_don_hien_tai: hàm cất đơn đang làm vào danh sách chờ
    #goi_lai_don: hàm nhận 1 đơn trong danh sách chờ để gọi lại về màn hình thanh toán
    #xoa_don_cho: hàm nhận 1 đơn trong danh sách chờ để xóa
    man_hinh_cho = ctk.CTkToplevel(cha)
    man_hinh_cho.title("Danh sách chờ")
    man_hinh_cho.geometry("820x520")
    man_hinh_cho.resizable(False,False)
    man_hinh_cho.rowconfigure(0,weight=1,uniform="hang")
    man_hinh_cho.columnconfigure(0,weight=1,uniform="cot")

    #chia thành 2 cột
    cho_frame = ctk.CTkFrame(man_hinh_cho,fg_color="#FFFFFF",bg_color="#FFFFFF")
    cho_frame.rowconfigure(0,weight=1,uniform="hang")
    cho_frame.columnconfigure(0,weight=7,uniform="cot")
    cho_frame.columnconfigure(1,weight=3,uniform="cot")
    cho_frame.grid(row=0,column=0,sticky="nsew")

    #frame trái: danh sách các đơn đang chờ
    trai_frame = ctk.CTkFrame(cho_frame,fg_color="#F5EBDC",bg_color="#FFFFFF")
    trai_frame.columnconfigure(0,weight=1)
    trai_frame.rowconfigure(1,weight=1)
    trai_frame.grid(row=0,column=0,sticky="nsew")
    tieu_de_frame = ctk.CTkFrame(trai_frame,fg_color="#F5EBDC")
    tieu_de_frame.grid(row=0,column=0,sticky="ew",padx=20,pady=(20,10))
    ctk.CTkLabel(tieu_de_frame,text="Các đơn đang chờ",text_color="#2E1F15",font=("arial",17,"bold")).pack(side="left")
    dem_cho_label = ctk.CTkLabel(tieu_de_frame,text="",text_color="#FFFFFF",fg_color=MAU_CHINH,corner_radius=11,
                    font=("arial",12,"bold"),width=30,height=22)
    dem_cho_label.pack(side="left",padx=(10,0))
    danh_sach_scroll = ctk.CTkScrollableFrame(trai_frame,fg_color="#F5EBDC",corner_radius=0)
    danh_sach_scroll.columnconfigure(0,weight=1)
    danh_sach_scroll.grid(row=1,column=0,sticky="nsew",padx=(14,8),pady=(0,14))

    #frame phải: đơn đang làm + nút hành động
    phai_frame = ctk.CTkFrame(cho_frame,fg_color="#FFFFFF",bg_color="#FFFFFF")
    phai_frame.columnconfigure(0,weight=1)
    phai_frame.rowconfigure(1,weight=1)
    phai_frame.grid(row=0,column=1,sticky="nsew")
    ctk.CTkLabel(phai_frame,text="Đơn đang làm",text_color="#2E1F15",font=("arial",17,"bold")).grid(row=0,column=0,sticky="w",padx=20,pady=(20,0))

    tong_frame = ctk.CTkFrame(phai_frame,fg_color="#FFFFFF")
    tong_frame.columnconfigure(0,weight=1)
    tong_frame.columnconfigure(1,weight=1)
    tong_frame.grid(row=1,column=0,sticky="new",padx=20,pady=(14,0))
    ctk.CTkFrame(tong_frame,height=1,fg_color="#E8DCCB").grid(row=0,column=0,columnspan=2,sticky="ew",pady=(0,8))
    so_ly_label = hien_thi_dong_tien(tong_frame,"Số ly",1)
    tong_tien_label = hien_thi_dong_tien(tong_frame,"Tổng tiền",2)
    ctk.CTkFrame(tong_frame,height=1,fg_color="#E8DCCB").grid(row=3,column=0,columnspan=2,sticky="ew",pady=8)
    so_don_cho_label = hien_thi_dong_tien(tong_frame,"Đang chờ",4,MAU_CHINH)
    goi_y_label = ctk.CTkLabel(tong_frame,text="",text_color="#7A6A5A",font=("arial",12),wraplength=190,justify="left")
    goi_y_label.grid(row=5,column=0,columnspan=2,sticky="w",pady=(10,0))

    nut_frame = ctk.CTkFrame(phai_frame,fg_color="#FFFFFF")
    nut_frame.columnconfigure(0,weight=1)
    nut_frame.grid(row=2,column=0,sticky="sew",padx=20,pady=(0,20))
    cho_button = ctk.CTkButton(nut_frame,text="Cho đơn vào danh sách chờ",height=40,corner_radius=10,
                    fg_color=MAU_CHINH,hover_color="#7F3B17",text_color="#FFFFFF",font=("arial",13,"bold"))
    cho_button.grid(row=0,column=0,sticky="ew",pady=(0,8))
    quay_lai_button = ctk.CTkButton(nut_frame,text="Quay lại",height=36,corner_radius=10,
                    fg_color="#FFFFFF",hover_color="#F5EBDC",border_color="#C9B296",border_width=1,
                    text_color="#2E1F15",font=("arial",12,"bold"))
    quay_lai_button.grid(row=1,column=0,sticky="ew")

    #xử lý
    def cap_nhat_phai():
        thong_tin = lay_don_hien_tai() if lay_don_hien_tai else {"so_coc":0,"tong":0}
        co_mon = thong_tin["so_coc"] > 0
        so_ly_label.configure(text=f"{thong_tin['so_coc']} ly")
        tong_tien_label.configure(text=dinh_dang_tien(thong_tin["tong"]))
        so_don_cho_label.configure(text=f"{len(danh_sach_cho)} đơn")
        dem_cho_label.configure(text=str(len(danh_sach_cho)))
        cho_button.configure(state="normal" if co_mon and cho_don_hien_tai else "disabled")
        if not co_mon:
            goi_y_label.configure(text="Chưa có món nào trong đơn đang làm.")
        elif danh_sach_cho:
            goi_y_label.configure(text="Khi gọi lại một đơn, đơn đang làm sẽ tự chuyển vào danh sách chờ.")
        else:
            goi_y_label.configure(text="Cất đơn lại để phục vụ khách khác, có thể gọi lại bất cứ lúc nào.")

    def tao_nut_xoa(cha_nut,don):
        #bấm lần 1 để xác nhận, bấm lần 2 mới xóa (tránh xóa nhầm)
        trang_thai = {"xac_nhan":False}
        nut = ctk.CTkButton(cha_nut,text="Xóa",width=96,height=32,corner_radius=10,border_width=1,font=("arial",12,"bold"))
        def mau_thuong():
            nut.configure(text="Xóa",fg_color="#FFFFFF",hover_color="#F5EBDC",border_color="#C9B296",text_color="#2E1F15")
        def tro_ve():
            if nut.winfo_exists():
                trang_thai["xac_nhan"] = False
                mau_thuong()
        def bam():
            if not trang_thai["xac_nhan"]:
                trang_thai["xac_nhan"] = True
                nut.configure(text="Chắc chắn?",fg_color="#B3261E",hover_color="#8E1E18",border_color="#B3261E",text_color="#FFFFFF")
                nut.after(2500,tro_ve)
            else:
                if xoa_don_cho is not None:
                    xoa_don_cho(don)
                ve_danh_sach()
                cap_nhat_phai()
        mau_thuong()
        nut.configure(command=bam)
        return nut

    def goi_lai(don):
        if goi_lai_don is not None:
            goi_lai_don(don)
        man_hinh_cho.destroy()

    def tao_the_don(hang,don):
        the = ctk.CTkFrame(danh_sach_scroll,fg_color="#FFFFFF",border_color="#C9B296",border_width=1,corner_radius=15)
        the.columnconfigure(0,weight=1)
        the.grid(row=hang,column=0,sticky="ew",padx=(0,4),pady=(0,10))

        #nội dung đơn (cột trái)
        noi_dung_frame = ctk.CTkFrame(the,fg_color="#FFFFFF")
        noi_dung_frame.grid(row=0,column=0,sticky="ew",padx=(16,0),pady=12)
        dau_frame = ctk.CTkFrame(noi_dung_frame,fg_color="#FFFFFF")
        dau_frame.pack(anchor="w")
        ctk.CTkLabel(dau_frame,text=f"Đơn #{don['ma']}",text_color="#FFFFFF",fg_color=MAU_CHINH,corner_radius=10,
                     font=("arial",12,"bold"),width=64,height=24).pack(side="left")
        ctk.CTkLabel(dau_frame,text=f"🕒 {don['gio']}",text_color="#7A6A5A",font=("arial",12)).pack(side="left",padx=(10,0))
        ctk.CTkLabel(noi_dung_frame,text=tom_tat_mon(don["mon"]),text_color="#2E1F15",font=("arial",13),
                     wraplength=330,justify="left",anchor="w").pack(anchor="w",pady=(8,0))
        if don.get("ghi_chu"):
            ghi_chu = don["ghi_chu"].replace("\n"," ")
            ghi_chu = ghi_chu if len(ghi_chu) <= 48 else ghi_chu[:47] + "…"
            ctk.CTkLabel(noi_dung_frame,text=f"📖 {ghi_chu}",text_color=MAU_CHINH,font=("arial",12),
                         wraplength=330,justify="left",anchor="w").pack(anchor="w",pady=(4,0))
        so_ly = sum(mon["so_luong"] for mon in don["mon"])
        cuoi_frame = ctk.CTkFrame(noi_dung_frame,fg_color="#FFFFFF")
        cuoi_frame.pack(anchor="w",pady=(8,0))
        ctk.CTkLabel(cuoi_frame,text=f"{so_ly} ly  ·  {dinh_dang_tien(don['tong'])}",text_color=MAU_CHINH,font=("arial",14,"bold")).pack(side="left")
        if don.get("giam_gia"):
            ctk.CTkLabel(cuoi_frame,text="🔖 Có giảm giá",text_color="#3F7D4E",font=("arial",12)).pack(side="left",padx=(10,0))

        #nút hành động (cột phải)
        nut_the_frame = ctk.CTkFrame(the,fg_color="#FFFFFF")
        nut_the_frame.grid(row=0,column=1,sticky="e",padx=14)
        ctk.CTkButton(nut_the_frame,text="Gọi lại",width=96,height=36,corner_radius=10,fg_color=MAU_CHINH,hover_color="#7F3B17",
                      text_color="#FFFFFF",font=("arial",13,"bold"),command=lambda: goi_lai(don)).pack(pady=(0,8))
        tao_nut_xoa(nut_the_frame,don).pack()

    def ve_danh_sach():
        for widget in danh_sach_scroll.winfo_children():
            widget.destroy()
        if not danh_sach_cho:
            trong_frame = ctk.CTkFrame(danh_sach_scroll,fg_color="#F5EBDC")
            trong_frame.grid(row=0,column=0,pady=(70,0))
            ctk.CTkLabel(trong_frame,text="🕒",font=("arial",44)).pack()
            ctk.CTkLabel(trong_frame,text="Chưa có đơn nào đang chờ",text_color="#2E1F15",font=("arial",15,"bold")).pack(pady=(6,0))
            ctk.CTkLabel(trong_frame,text="Bấm “Cho đơn vào danh sách chờ” để cất đơn đang làm.",text_color="#7A6A5A",
                         font=("arial",12),wraplength=340).pack(pady=(4,0))
            return
        for hang,don in enumerate(danh_sach_cho):
            tao_the_don(hang,don)

    def cho_don():
        if cho_don_hien_tai is not None:
            cho_don_hien_tai()
        ve_danh_sach()
        cap_nhat_phai()

    cho_button.configure(command=cho_don)
    quay_lai_button.configure(command=man_hinh_cho.destroy)

    ve_danh_sach()
    cap_nhat_phai()

    #khóa màn hình chính khi mở màn hình danh sách chờ
    man_hinh_cho.wait_visibility()
    man_hinh_cho.grab_set()