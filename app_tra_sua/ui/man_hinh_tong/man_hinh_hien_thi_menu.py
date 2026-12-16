# import tkinter as tk
# import customtkinter as ctk
# from models import DoUong,LoaiDoUong
# from logic import hien_thi_trang_do_uong,hien_thi_trang_do_uong_ban_dau,lay_data,lay_do_uong_da_phan_loai
# def phan_loai(them_do_uong,cha,loai,row,column,padx_trai,padx_phai,menu_frame):
#     danh_muc_san_pham = lay_do_uong_da_phan_loai(loai.id)
#     button = ctk.CTkButton(
#         cha,
#         width=130,
#         height=35,
#         text=loai.ten,
#         font=("arial",12,"bold"),
#         fg_color="#FFFFFF",
#         text_color="#2E1F15",
#         corner_radius=20,
#         border_color="#C9B296",
#         border_width=2,
#         command= lambda :hien_thi_trang_do_uong_ban_dau(them_do_uong,danh_muc_san_pham, menu_frame)
#         )
#     button.grid(row =row ,column=column,padx=(padx_trai,padx_phai))


# def hien_thi_menu(man_hinh_nen:ctk.CTkFrame, them_do_uong):
#     danh_muc_san_pham = lay_do_uong_da_phan_loai(1)
#     man_hinh_menu =ctk.CTkFrame(
#         man_hinh_nen,
#         bg_color="#FBF6EF",
#         )
#     man_hinh_menu.rowconfigure(0,weight=1,uniform="hang",)
#     man_hinh_menu.rowconfigure(1,weight=8,uniform="hang")
#     man_hinh_menu.rowconfigure(2,weight=1,uniform="hang")
#     man_hinh_menu.columnconfigure(0,weight=1,uniform="cot")
#     man_hinh_menu.grid(row=0,column=0,sticky="nsew")


#     menu_frame = tk.Frame(man_hinh_menu,bg="#F5EBDC")
#     for hang in range(3):
#         menu_frame.rowconfigure(hang,weight=1,uniform="hang")

#     for cot in range(5):
#         menu_frame.columnconfigure(cot,weight=1,uniform="cot") 

#     menu_frame.grid(row=1,column=0,sticky="nsew")

#     #TODO: phân loại (8 cột , 1 hàng)
#     phan_loai_frame = tk.Frame(man_hinh_menu,bg="#F5EBDC")
#     phan_loai_frame.grid(row=0,column=0,sticky="nsew")

#     phan_loai_frame.rowconfigure(0,weight=1,uniform="hang")
#     phan_loai_frame.columnconfigure(0,weight=4,uniform="cot")
#     phan_loai_frame.columnconfigure(1,weight=4,uniform="cot")
#     phan_loai_frame.columnconfigure(2,weight=4,uniform="cot")
#     phan_loai_frame.columnconfigure(3,weight=4,uniform="cot")
#     phan_loai_frame.columnconfigure(4,weight=4,uniform="cot")
#     phan_loai_frame.columnconfigure(5,weight=4,uniform="cot")
#     phan_loai_frame.columnconfigure(6,weight=4,uniform="cot")
#     phan_loai_frame.columnconfigure(7,weight=2,uniform="cot")

#     data_loai_do_uong = lay_data("select * from loai_do_uong") 
#     loai_do_uongs=[LoaiDoUong(loai["ID"],loai["ten"]) for loai in data_loai_do_uong] #1 lần lặp 1 dòng trong db
#     for loai_do_uong in loai_do_uongs:
#         padx_trai = 0
#         padx_phai = 0
#         if loai_do_uong.id ==1:
#             padx_trai = 15
#         else:
#             padx_trai = 10

#         phan_loai(them_do_uong,phan_loai_frame,loai_do_uong,0,loai_do_uong.id-1,padx_trai,padx_phai, menu_frame)
#     #tìm kiếm sản phẩm
#     tim_kiem_button =ctk.CTkButton(
#         phan_loai_frame,
#         width = 35,
#         height =35,
#         corner_radius=15,
#         border_color="#C9B296",
#         border_width=2,
#         text ="🔍",
#         font=("arial",18,"bold"),
#         fg_color="#FFFFFF",
#         text_color="#2E1F15"
#         )
#     tim_kiem_button.grid(row=0,column=7)
#     #TODO: menu
#     so_trang_toi_da = len(danh_muc_san_pham)//15+1
        


#     hien_thi_trang_do_uong_ban_dau(them_do_uong,danh_muc_san_pham,menu_frame,trang=1)

#     #TODO: chân trang
#     chan_trang_frame = tk.Frame(man_hinh_menu,bg="#F5EBDC")
#     chan_trang_frame.columnconfigure(0,weight=7,uniform="cot")
#     chan_trang_frame.columnconfigure(1,weight=3,uniform="cot")
#     chan_trang_frame.rowconfigure(0,weight=1,uniform="hang")
#     chan_trang_frame.grid(row=2,column=0,sticky="nsew",pady =(0,15))

#     #thông tin thêm
#     thong_tin_them_frame = tk.Frame(chan_trang_frame,bg="#F5EBDC")
#     thong_tin_them_frame.columnconfigure(0,weight=5,uniform="cot")
#     thong_tin_them_frame.columnconfigure(1,weight=7,uniform="cot")
#     thong_tin_them_frame.rowconfigure(0,weight=1,uniform="hang")
#     so_dien_thoai_label = tk.Label(thong_tin_them_frame,
#     text="☎ hotline: 0354253505",
#     font=("arial",20,"bold"),
#     bg="#F5EBDC"
#     )
#     so_dien_thoai_label.grid(column=0,row=0,sticky="w",padx =(15,0))

#     phien_ban_label = tk.Label(thong_tin_them_frame,
#         text="Phiên bản: 0.0.3.6",
#         font=("arial",20,"bold"),
#         bg="#F5EBDC"
#         )
#     phien_ban_label.grid(column=1,row=0,sticky="w")

#     thong_tin_them_frame.grid(row=0,column=0,sticky="nsew")


#     #đổi trang
#     doi_trang_frame = tk.Frame(chan_trang_frame,bg="#F5EBDC")
#     doi_trang_frame.columnconfigure(0,weight = 6 ,uniform="cot")
#     doi_trang_frame.columnconfigure(1,weight = 2 ,uniform="cot")
#     doi_trang_frame.columnconfigure(2,weight = 2 ,uniform="cot")
#     doi_trang_frame.rowconfigure(0,weight = 1 ,uniform="hang")
#     doi_trang_frame.grid(row=0,column=1,sticky="nsew")

#     trang = tk.StringVar(value=1)
#     so_trang_label = tk.Label(doi_trang_frame,text=f"{trang.get()}/{so_trang_toi_da}",font=("arial",20,"bold"),bg="#F5EBDC")
#     so_trang_label.grid(row=0,column=0,sticky="e",pady=(0,15),padx=(0,5))

#     trang_truoc_button=ctk.CTkButton(
#         doi_trang_frame,
#         corner_radius=20,text="◀",
#         fg_color="#FFFFFF",
#         text_color="#000000",
#         width = 56,
#         height =44,
#         font=("arial",16),
#         border_color="#C9B296",
#         border_width=2,
#         command= lambda : hien_thi_trang_do_uong(
#             them_do_uong=them_do_uong,
#             danh_muc_san_pham=danh_muc_san_pham,
#             menu_frame=menu_frame,
#             trang=trang,
#             so_trang_label=so_trang_label,
#             buoc=-1,
#             so_trang_toi_da=so_trang_toi_da
#         )
#         )
#     trang_truoc_button.grid(row=0,column=1,sticky="e",pady=(0,15),padx=(0,3))
#     trang_sau_button = ctk.CTkButton(
#         doi_trang_frame,
#         corner_radius=20,
#         text="▶",
#         fg_color="#FFFFFF",
#         text_color="#000000",
#         width = 56,
#         height= 44,
#         font=("arial",16),
#         border_color="#C9B296",
#         border_width=2,
#         command= lambda: hien_thi_trang_do_uong(
#             them_do_uong=them_do_uong,
#             danh_muc_san_pham=danh_muc_san_pham,
#             menu_frame=menu_frame,
#             trang=trang,
#             so_trang_label=so_trang_label,
#             buoc=1,
#             so_trang_toi_da=so_trang_toi_da
#         )
#         )
#     trang_sau_button.grid(row=0,column=2,sticky="w",pady=(0,15),padx=(3,0))

#     return man_hinh_menu






import tkinter as tk
import customtkinter as ctk
from models import DoUong,LoaiDoUong
from logic import hien_thi_trang_do_uong,hien_thi_trang_do_uong_ban_dau,lay_data,lay_do_uong_da_phan_loai
import unicodedata
def chuan_hoa_tim_kiem(chuoi):
    #bỏ dấu + chữ thường để gõ "tra dao" vẫn tìm ra "Trà đào"
    chuoi = str(chuoi).lower().replace("đ","d")
    chuoi = unicodedata.normalize("NFD",chuoi)
    return "".join(ky_tu for ky_tu in chuoi if unicodedata.category(ky_tu) != "Mn").strip()

def sang_nut_phan_loai(nut_duoc_chon,cac_nut_phan_loai):
    for nut in cac_nut_phan_loai:
        if nut is nut_duoc_chon:
            nut.configure(fg_color="#8A4318",text_color="#FFFFFF",border_color="#8A4318",hover_color="#8A4318")
        else:
            nut.configure(fg_color="#FFFFFF",text_color="#2E1F15",border_color="#C9B296",hover_color="#F5EBDC")


def phan_loai(them_do_uong,cha,loai,row,column,padx_trai,padx_phai,menu_frame,cac_nut_phan_loai,doi_loai):
    danh_muc_san_pham = lay_do_uong_da_phan_loai(loai.id)
    button = ctk.CTkButton(
        cha,
        width=130,
        height=35,
        text=loai.ten,
        font=("arial",12,"bold"),
        fg_color="#FFFFFF",
        text_color="#2E1F15",
        corner_radius=20,
        border_color="#C9B296",
        border_width=2,
        hover_color="#F5EBDC",
        command= lambda :[hien_thi_trang_do_uong_ban_dau(them_do_uong,danh_muc_san_pham, menu_frame),sang_nut_phan_loai(button,cac_nut_phan_loai),doi_loai(danh_muc_san_pham)]
        )
    button.grid(row =row ,column=column,padx=(padx_trai,padx_phai))
    cac_nut_phan_loai.append(button)
    if loai.id == 1:
        sang_nut_phan_loai(button,cac_nut_phan_loai)


def hien_thi_menu(man_hinh_nen:ctk.CTkFrame, them_do_uong):
    danh_muc_san_pham = lay_do_uong_da_phan_loai(1)
    man_hinh_menu =ctk.CTkFrame(
        man_hinh_nen,
        bg_color="#FBF6EF",
        )
    man_hinh_menu.rowconfigure(0,weight=1,uniform="hang",)
    man_hinh_menu.rowconfigure(1,weight=8,uniform="hang")
    man_hinh_menu.rowconfigure(2,weight=1,uniform="hang")
    man_hinh_menu.columnconfigure(0,weight=1,uniform="cot")
    man_hinh_menu.grid(row=0,column=0,sticky="nsew")


    menu_frame = tk.Frame(man_hinh_menu,bg="#F5EBDC")
    for hang in range(3):
        menu_frame.rowconfigure(hang,weight=1,uniform="hang")

    for cot in range(5):
        menu_frame.columnconfigure(cot,weight=1,uniform="cot") 

    menu_frame.grid(row=1,column=0,sticky="nsew")

    #TODO: phân loại (8 cột , 1 hàng)
    phan_loai_frame = tk.Frame(man_hinh_menu,bg="#F5EBDC")
    phan_loai_frame.grid(row=0,column=0,sticky="nsew")

    phan_loai_frame.rowconfigure(0,weight=1,uniform="hang")
    phan_loai_frame.columnconfigure(0,weight=4,uniform="cot")
    phan_loai_frame.columnconfigure(1,weight=4,uniform="cot")
    phan_loai_frame.columnconfigure(2,weight=4,uniform="cot")
    phan_loai_frame.columnconfigure(3,weight=4,uniform="cot")
    phan_loai_frame.columnconfigure(4,weight=4,uniform="cot")
    phan_loai_frame.columnconfigure(5,weight=4,uniform="cot")
    phan_loai_frame.columnconfigure(6,weight=4,uniform="cot")
    phan_loai_frame.columnconfigure(7,weight=2,uniform="cot")

    data_loai_do_uong = lay_data("select * from loai_do_uong") 
    loai_do_uongs=[LoaiDoUong(loai["ID"],loai["ten"]) for loai in data_loai_do_uong] #1 lần lặp 1 dòng trong db
    cac_nut_phan_loai = []

    def doi_loai(danh_muc_moi):
        nonlocal danh_muc_san_pham, so_trang_toi_da
        danh_muc_san_pham = danh_muc_moi
        so_trang_toi_da = max(1,(len(danh_muc_moi)+14)//15)
        trang.set(1)
        so_trang_label.configure(text=f"1/{so_trang_toi_da}")

    for loai_do_uong in loai_do_uongs:
        padx_trai = 0
        padx_phai = 0
        if loai_do_uong.id ==1:
            padx_trai = 15
        else:
            padx_trai = 10

        phan_loai(them_do_uong,phan_loai_frame,loai_do_uong,0,loai_do_uong.id-1,padx_trai,padx_phai, menu_frame,cac_nut_phan_loai,doi_loai)
    #tìm kiếm sản phẩm
    tim_kiem_button =ctk.CTkButton(
        phan_loai_frame,
        width = 35,
        height =35,
        corner_radius=15,
        border_color="#C9B296",
        border_width=2,
        text ="🔍",
        font=("arial",18,"bold"),
        fg_color="#FFFFFF",
        text_color="#2E1F15"
        )
    tim_kiem_button.grid(row=0,column=7)

    #bấm 🔍 mở ô tìm kiếm: gõ đến đâu menu hiện các đồ uống khớp (tìm trong tất cả loại, gõ không dấu vẫn ra)
    cua_so_tim_kiem = {"cua_so":None}
    def mo_tim_kiem():
        cu = cua_so_tim_kiem["cua_so"]
        if cu is not None and cu.winfo_exists():
            cu.lift()
            cu.focus_force()
            return
        danh_muc_truoc = danh_muc_san_pham #loại đang xem trước khi tìm, để trả lại khi đóng ô tìm kiếm
        nut_truoc = next((n for n in cac_nut_phan_loai if str(n.cget("fg_color")).upper() == "#8A4318"),None)
        tat_ca_do_uong = []
        for loai in loai_do_uongs:
            tat_ca_do_uong.extend(lay_do_uong_da_phan_loai(loai.id))
        ket_qua_hien_tai = {"ds":None}

        cua_so = ctk.CTkToplevel(tim_kiem_button.winfo_toplevel())
        cua_so_tim_kiem["cua_so"] = cua_so
        cua_so.title("Tìm đồ uống")
        x = max(0,tim_kiem_button.winfo_rootx() + tim_kiem_button.winfo_width() - 320)
        y = tim_kiem_button.winfo_rooty() + tim_kiem_button.winfo_height() + 6
        cua_so.geometry(f"320x64+{x}+{y}")
        cua_so.resizable(False,False)
        cua_so.transient(tim_kiem_button.winfo_toplevel())

        tu_khoa = tk.StringVar()
        o_tim_kiem = ctk.CTkEntry(cua_so,textvariable=tu_khoa,placeholder_text="Tìm đồ uống...",height=36,corner_radius=15,
                                  border_color="#C9B296",border_width=2,fg_color="#FFFFFF",text_color="#2E1F15",font=("arial",13))
        o_tim_kiem.pack(fill="x",padx=14,pady=14)

        def loc(*_):
            tu_khoa_chuan = chuan_hoa_tim_kiem(tu_khoa.get())
            if tu_khoa_chuan:
                ket_qua = [d for d in tat_ca_do_uong if tu_khoa_chuan in chuan_hoa_tim_kiem(d.ten)]
                sang_nut_phan_loai(None,cac_nut_phan_loai) #đang tìm thì không loại nào được sáng
            else:
                ket_qua = danh_muc_truoc
                if nut_truoc is not None:
                    sang_nut_phan_loai(nut_truoc,cac_nut_phan_loai)
            ket_qua_hien_tai["ds"] = ket_qua
            hien_thi_trang_do_uong_ban_dau(them_do_uong,ket_qua,menu_frame)
            doi_loai(ket_qua)

        def dong():
            #đóng ô tìm kiếm: nếu menu vẫn đang hiện kết quả tìm thì trả về loại đang xem trước đó
            if ket_qua_hien_tai["ds"] is not None and danh_muc_san_pham is ket_qua_hien_tai["ds"] and tu_khoa.get().strip():
                hien_thi_trang_do_uong_ban_dau(them_do_uong,danh_muc_truoc,menu_frame)
                doi_loai(danh_muc_truoc)
                if nut_truoc is not None:
                    sang_nut_phan_loai(nut_truoc,cac_nut_phan_loai)
            cua_so_tim_kiem["cua_so"] = None
            cua_so.destroy()

        tu_khoa.trace_add("write",loc)
        cua_so.protocol("WM_DELETE_WINDOW",dong)
        o_tim_kiem.bind("<Escape>",lambda e: dong())
        cua_so.after(200,o_tim_kiem.focus)

    tim_kiem_button.configure(command=mo_tim_kiem)
    #TODO: menu
    so_trang_toi_da = max(1,(len(danh_muc_san_pham)+14)//15)
        


    hien_thi_trang_do_uong_ban_dau(them_do_uong,danh_muc_san_pham,menu_frame,trang=1)

    #TODO: chân trang
    chan_trang_frame = tk.Frame(man_hinh_menu,bg="#F5EBDC")
    chan_trang_frame.columnconfigure(0,weight=7,uniform="cot")
    chan_trang_frame.columnconfigure(1,weight=3,uniform="cot")
    chan_trang_frame.rowconfigure(0,weight=1,uniform="hang")
    chan_trang_frame.grid(row=2,column=0,sticky="nsew",pady =(0,15))

    #thông tin thêm
    thong_tin_them_frame = tk.Frame(chan_trang_frame,bg="#F5EBDC")
    thong_tin_them_frame.columnconfigure(0,weight=5,uniform="cot")
    thong_tin_them_frame.columnconfigure(1,weight=7,uniform="cot")
    thong_tin_them_frame.rowconfigure(0,weight=1,uniform="hang")
    so_dien_thoai_label = tk.Label(thong_tin_them_frame,
    text="☎ hotline: 0354253505",
    font=("arial",20,"bold"),
    bg="#F5EBDC"
    )
    so_dien_thoai_label.grid(column=0,row=0,sticky="w",padx =(15,0))

    phien_ban_label = tk.Label(thong_tin_them_frame,
        text="Phiên bản: 0.0.3.6",
        font=("arial",20,"bold"),
        bg="#F5EBDC"
        )
    phien_ban_label.grid(column=1,row=0,sticky="w")

    thong_tin_them_frame.grid(row=0,column=0,sticky="nsew")


    #đổi trang
    doi_trang_frame = tk.Frame(chan_trang_frame,bg="#F5EBDC")
    doi_trang_frame.columnconfigure(0,weight = 6 ,uniform="cot")
    doi_trang_frame.columnconfigure(1,weight = 2 ,uniform="cot")
    doi_trang_frame.columnconfigure(2,weight = 2 ,uniform="cot")
    doi_trang_frame.rowconfigure(0,weight = 1 ,uniform="hang")
    doi_trang_frame.grid(row=0,column=1,sticky="nsew")

    trang = tk.StringVar(value=1)
    so_trang_label = tk.Label(doi_trang_frame,text=f"{trang.get()}/{so_trang_toi_da}",font=("arial",20,"bold"),bg="#F5EBDC")
    so_trang_label.grid(row=0,column=0,sticky="e",pady=(0,15),padx=(0,5))

    trang_truoc_button=ctk.CTkButton(
        doi_trang_frame,
        corner_radius=20,text="◀",
        fg_color="#FFFFFF",
        text_color="#000000",
        width = 56,
        height =44,
        font=("arial",16),
        border_color="#C9B296",
        border_width=2,
        command= lambda : hien_thi_trang_do_uong(
            them_do_uong=them_do_uong,
            danh_muc_san_pham=danh_muc_san_pham,
            menu_frame=menu_frame,
            trang=trang,
            so_trang_label=so_trang_label,
            buoc=-1,
            so_trang_toi_da=so_trang_toi_da
        )
        )
    trang_truoc_button.grid(row=0,column=1,sticky="e",pady=(0,15),padx=(0,3))
    trang_sau_button = ctk.CTkButton(
        doi_trang_frame,
        corner_radius=20,
        text="▶",
        fg_color="#FFFFFF",
        text_color="#000000",
        width = 56,
        height= 44,
        font=("arial",16),
        border_color="#C9B296",
        border_width=2,
        command= lambda: hien_thi_trang_do_uong(
            them_do_uong=them_do_uong,
            danh_muc_san_pham=danh_muc_san_pham,
            menu_frame=menu_frame,
            trang=trang,
            so_trang_label=so_trang_label,
            buoc=1,
            so_trang_toi_da=so_trang_toi_da
        )
        )
    trang_sau_button.grid(row=0,column=2,sticky="w",pady=(0,15),padx=(3,0))

    return man_hinh_menu