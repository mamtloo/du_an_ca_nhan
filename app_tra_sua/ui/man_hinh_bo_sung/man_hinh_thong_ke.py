import customtkinter as ctk
import unicodedata

MAU_CHINH = "#8A4318"

def dinh_dang_tien(so_tien):
    return f"{so_tien:,.0f}".replace(",",".") + "đ"

def chuan_hoa(chuoi):
    #bỏ dấu + chữ thường để nhận ra hình thức thanh toán dù được lưu dưới dạng nào
    chuoi = str(chuoi).lower().replace("đ","d")
    chuoi = unicodedata.normalize("NFD",chuoi)
    return "".join(ky_tu for ky_tu in chuoi if unicodedata.category(ky_tu) != "Mn").strip()

def phan_loai_hinh_thuc(hinh_thuc):
    #trả về "chuyen_khoan", "tien_mat" hoặc "khac" (đơn chưa ghi hình thức thanh toán)
    ten = chuan_hoa(hinh_thuc or "")
    if "chuyen" in ten or "bank" in ten or "qr" in ten:
        return "chuyen_khoan"
    if "mat" in ten or "cash" in ten:
        return "tien_mat"
    return "khac"

def tinh_thong_ke(lich_su_don):
    #lich_su_don: list các đơn đã hoàn tất, mỗi đơn {"mon":[{"ten","so_luong",...}],"tong","hinh_thuc",...}
    ket_qua = {
        "doanh_thu":0,
        "so_don":len(lich_su_don),
        "so_coc":0,
        "hinh_thuc":{khoa:{"doanh_thu":0,"so_don":0} for khoa in ("chuyen_khoan","tien_mat","khac")},
        "top":[]
    }
    ban_ra = {}
    for don in lich_su_don:
        tong = int(don.get("tong",0))
        ket_qua["doanh_thu"] += tong
        nhom = ket_qua["hinh_thuc"][phan_loai_hinh_thuc(don.get("hinh_thuc"))]
        nhom["doanh_thu"] += tong
        nhom["so_don"] += 1
        for mon in don.get("mon",[]):
            so_luong = int(mon["so_luong"])
            ket_qua["so_coc"] += so_luong
            ban_ra[mon["ten"]] = ban_ra.get(mon["ten"],0) + so_luong
    ket_qua["top"] = sorted(ban_ra.items(),key=lambda muc:(-muc[1],muc[0]))[:5] #5 món bán nhiều nhất
    return ket_qua

def tao_the_so(cha,tieu_de,gia_tri,cot):
    the = ctk.CTkFrame(cha,fg_color="#FFFFFF",border_color="#C9B296",border_width=1,corner_radius=15)
    the.grid(row=0,column=cot,sticky="nsew",padx=6)
    ctk.CTkLabel(the,text=tieu_de,text_color="#7A6A5A",font=("arial",12)).pack(anchor="w",padx=16,pady=(12,0))
    ctk.CTkLabel(the,text=gia_tri,text_color=MAU_CHINH,font=("arial",22,"bold")).pack(anchor="w",padx=16,pady=(2,12))

def tao_dong_hinh_thuc(cha,ten,du_lieu,hang):
    dong = ctk.CTkFrame(cha,fg_color="#FFFFFF")
    dong.columnconfigure(0,weight=1)
    dong.grid(row=hang,column=0,sticky="ew",padx=16,pady=(0,12))
    ctk.CTkLabel(dong,text=ten,text_color="#2E1F15",font=("arial",13,"bold")).grid(row=0,column=0,sticky="w")
    ctk.CTkLabel(dong,text=dinh_dang_tien(du_lieu["doanh_thu"]),text_color=MAU_CHINH,font=("arial",18,"bold")).grid(row=0,column=1,sticky="e")
    ctk.CTkLabel(dong,text=f"{du_lieu['so_don']} đơn",text_color="#7A6A5A",font=("arial",12)).grid(row=1,column=0,sticky="w")

def hien_thi_man_hinh_thong_ke(cha,lich_su_don:list):
    #lich_su_don: list các đơn đã bấm "Hoàn tất" ở màn hình danh sách chờ
    thong_ke = tinh_thong_ke(lich_su_don)
    man_hinh = ctk.CTkToplevel(cha)
    man_hinh.title("Thống kê bán hàng")
    man_hinh.geometry("820x520")
    man_hinh.resizable(False,False)
    man_hinh.configure(fg_color="#F5EBDC")
    man_hinh.columnconfigure(0,weight=1)
    man_hinh.rowconfigure(2,weight=1)

    #tiêu đề
    tieu_de_frame = ctk.CTkFrame(man_hinh,fg_color="#F5EBDC")
    tieu_de_frame.grid(row=0,column=0,sticky="ew",padx=20,pady=(20,10))
    ctk.CTkLabel(tieu_de_frame,text="Thống kê bán hàng",text_color="#2E1F15",font=("arial",17,"bold")).pack(side="left")
    ctk.CTkLabel(tieu_de_frame,text="Tính trên các đơn đã bấm “Hoàn tất”",text_color="#7A6A5A",font=("arial",12)).pack(side="left",padx=(12,0))

    #doanh thu / số đơn / số cốc
    the_frame = ctk.CTkFrame(man_hinh,fg_color="#F5EBDC")
    the_frame.grid(row=1,column=0,sticky="ew",padx=14)
    for cot in range(3):
        the_frame.columnconfigure(cot,weight=1,uniform="cot")
    tao_the_so(the_frame,"Doanh thu",dinh_dang_tien(thong_ke["doanh_thu"]),0)
    tao_the_so(the_frame,"Tổng số đơn hàng",f"{thong_ke['so_don']} đơn",1)
    tao_the_so(the_frame,"Tổng số cốc đã bán",f"{thong_ke['so_coc']} ly",2)

    duoi_frame = ctk.CTkFrame(man_hinh,fg_color="#F5EBDC")
    duoi_frame.grid(row=2,column=0,sticky="nsew",padx=14,pady=(12,0))
    duoi_frame.rowconfigure(0,weight=1)
    duoi_frame.columnconfigure(0,weight=1,uniform="cot")
    duoi_frame.columnconfigure(1,weight=1,uniform="cot")

    #doanh thu theo hình thức thanh toán (trái)
    trai = ctk.CTkFrame(duoi_frame,fg_color="#FFFFFF",border_color="#C9B296",border_width=1,corner_radius=15)
    trai.grid(row=0,column=0,sticky="nsew",padx=6)
    trai.columnconfigure(0,weight=1)
    ctk.CTkLabel(trai,text="Doanh thu theo hình thức",text_color="#2E1F15",font=("arial",14,"bold")).grid(row=0,column=0,sticky="w",padx=16,pady=(14,10))
    tao_dong_hinh_thuc(trai,"💳 Chuyển khoản",thong_ke["hinh_thuc"]["chuyen_khoan"],1)
    tao_dong_hinh_thuc(trai,"💵 Tiền mặt",thong_ke["hinh_thuc"]["tien_mat"],2)
    if thong_ke["hinh_thuc"]["khac"]["so_don"] > 0:
        tao_dong_hinh_thuc(trai,"Chưa ghi hình thức",thong_ke["hinh_thuc"]["khac"],3)

    #sản phẩm bán chạy nhất (phải)
    phai = ctk.CTkFrame(duoi_frame,fg_color="#FFFFFF",border_color="#C9B296",border_width=1,corner_radius=15)
    phai.grid(row=0,column=1,sticky="nsew",padx=6)
    ctk.CTkLabel(phai,text="Sản phẩm bán chạy nhất",text_color="#2E1F15",font=("arial",14,"bold")).pack(anchor="w",padx=16,pady=(14,8))
    if not thong_ke["top"]:
        ctk.CTkLabel(phai,text="Chưa có đơn nào hoàn tất.",text_color="#7A6A5A",font=("arial",12)).pack(anchor="w",padx=16)
    else:
        nhieu_nhat = thong_ke["top"][0][1]
        for thu_tu,(ten,so_luong) in enumerate(thong_ke["top"],start=1):
            muc = ctk.CTkFrame(phai,fg_color="#FFFFFF")
            muc.pack(fill="x",padx=16,pady=(0,8))
            dau = ctk.CTkFrame(muc,fg_color="#FFFFFF")
            dau.pack(fill="x")
            ten_hien_thi = ten 
            ctk.CTkLabel(dau,text=f"{'🏆' if thu_tu == 1 else thu_tu}  {ten_hien_thi}",
                         text_color=MAU_CHINH if thu_tu == 1 else "#2E1F15",
                         font=("arial",13,"bold" if thu_tu == 1 else "normal")).pack(side="left")
            ctk.CTkLabel(dau,text=f"{so_luong} ly",text_color="#7A6A5A",font=("arial",12)).pack(side="right")
            thanh = ctk.CTkProgressBar(muc,height=8,fg_color="#E8DCCB",progress_color=MAU_CHINH)
            thanh.set(so_luong/nhieu_nhat)
            thanh.pack(fill="x",pady=(3,0))

    ctk.CTkButton(man_hinh,text="Đóng",height=36,corner_radius=10,fg_color="#FFFFFF",hover_color="#F5EBDC",
                  border_color="#C9B296",border_width=1,text_color="#2E1F15",font=("arial",12,"bold"),
                  command=man_hinh.destroy).grid(row=3,column=0,sticky="e",padx=20,pady=14)

    #khóa màn hình chính khi mở màn hình thống kê
    man_hinh.wait_visibility()
    man_hinh.grab_set()