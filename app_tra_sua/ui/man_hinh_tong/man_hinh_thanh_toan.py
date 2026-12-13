import tkinter as tk
import customtkinter as ctk
from ui.man_hinh_bo_sung.man_hinh_tuy_chon import hien_thi_size_button
from ui.man_hinh_bo_sung.man_hinh_tuy_chon import hien_thi_man_hinh_tuy_chon

def frame_san_pham_da_chon(danh_muc_san_pham, san_pham_da_chon_frame, man_hinh_nen):

    for index, do_uong in enumerate(danh_muc_san_pham):
        khung_san_pham_frame = tk.Frame(san_pham_da_chon_frame,bg="#FFFFFF")
        khung_san_pham_frame.columnconfigure(0,weight=8,uniform="cot")
        khung_san_pham_frame.columnconfigure(1,weight=6,uniform="cot")
        khung_san_pham_frame.columnconfigure(2,weight=4,uniform="cot")
        khung_san_pham_frame.columnconfigure(3,weight=3,uniform="cot")
        khung_san_pham_frame.columnconfigure(4,weight=3,uniform="cot")
        khung_san_pham_frame.rowconfigure(0,weight=1,uniform="hang")
        khung_san_pham_frame.grid(row=index,column=0,sticky="nsew", pady=(0,50))
        #tên sản phẩm 
        ten_san_pham_da_chon_label = ctk.CTkLabel(
            khung_san_pham_frame,
            text =f"{index+1}. {do_uong.ten}",
            font=("arial",15,"bold"),
            justify="left",
            anchor="w",
            wraplength=120
            )
        
        ten_san_pham_da_chon_label.grid(row=0,column=0,sticky="w",padx=(5,0))
        # ô số lượng sản phẩm(tạo khung để căn vị trí các button) 
        so_luong_san_pham_frame = tk.Frame(khung_san_pham_frame,bg="#FFFFFF")
        so_luong_san_pham_frame.columnconfigure(0,weight=1,uniform="cot")
        so_luong_san_pham_frame.rowconfigure(0,weight=1,uniform="hang")
        so_luong_san_pham_frame.grid(row=0,column=1, sticky="nsew")
        #khung nhập số lượng sản phẩm
        so_luong = tk.StringVar(value=1)
        so_luong_san_pham_entry = ctk.CTkEntry(so_luong_san_pham_frame,
            corner_radius=1000,
            textvariable=so_luong,
            justify = "center",
            width = 220,
            height =30,
            font=("arial",15,"bold"),
            text_color="#2E1F15",
            placeholder_text_color="#2E1F15",
            border_color="#8A4318",
            fg_color = "#FFFFFF",
            bg_color= "#FFFFFF"
            )
        so_luong_san_pham_entry.grid(row=0,column=0)

        tang_san_pham_button = ctk.CTkButton(
            so_luong_san_pham_frame,
            text="➕",
            width=16,
            height=16,
            fg_color = "#FFFFFF",
            bg_color= "#FFFFFF",
            corner_radius=8,
            font=("arial",10,"bold"),
            text_color="#2E1F15",
            )
        tang_san_pham_button.place(relx=0.95,rely=0.5,anchor="e")

        giam_san_pham_button = ctk.CTkButton(
            so_luong_san_pham_frame,
            text="➖",
            width=16,
            height=16,
            fg_color = "#FFFFFF",
            bg_color= "#FFFFFF",
            corner_radius=8,
            font=("arial",10,"bold"),
            text_color="#2E1F15"
            )
        giam_san_pham_button.place(relx=0.05,rely=0.5,anchor="w")

        

        # giá sản phẩm đã lựa chọn
        gia_san_pham_da_chon_label = ctk.CTkLabel(
            khung_san_pham_frame,
            text="35.000",
            font=("arial",15,"bold")
            )
        gia_san_pham_da_chon_label.grid(row=0,column=2,sticky="nsew")

        #nút option
        option_button = ctk.CTkButton(
            khung_san_pham_frame,
            text ="●●●",
            corner_radius=15,
            width=30,
            height=30,
            font=("arial",8,"bold"),
            fg_color="#E8D8C3",
            text_color="#2E1F15",
            command= lambda :hien_thi_man_hinh_tuy_chon(man_hinh_nen)
            )
        option_button.grid(row = 0,column =3)

        #xóa sản phẩm button
        xoa_san_pham_button = ctk.CTkButton(
            khung_san_pham_frame,
            text ="X",
            corner_radius=15,
            width=30,
            height=30,
            font=("arial",10,"bold"),
            fg_color="#E8D8C3",
            text_color="#2E1F15",
            )
        xoa_san_pham_button.grid(row=0,column =4)
        
    
def hien_thi_thanh_toan (man_hinh_nen:ctk.CTkFrame):
    man_hinh_thanh_toan = ctk.CTkFrame(
        man_hinh_nen ,
        bg_color="#FFFFFF"
        )
    man_hinh_thanh_toan.rowconfigure(0,weight=1,uniform="hang")
    man_hinh_thanh_toan.rowconfigure(1,weight=7,uniform="hang")
    man_hinh_thanh_toan.rowconfigure(2,weight=1,uniform="hang")
    man_hinh_thanh_toan.rowconfigure(3,weight=1,uniform="hang")
    man_hinh_thanh_toan.columnconfigure(0,weight=1,uniform="cot")
    man_hinh_thanh_toan.grid(row=0,column=1,sticky="nsew")

    #TODO: tìm kiếm sản phẩm
    tim_kiem_san_pham_da_chon_frame = tk.Frame(man_hinh_thanh_toan,bg="#FFFFFF")
    tim_kiem_san_pham_da_chon_frame.grid(row=0,column=0,sticky="nsew")
    tim_kiem_san_pham_da_chon_frame.rowconfigure(0,weight=1,uniform="hang")
    tim_kiem_san_pham_da_chon_frame.columnconfigure(0,weight=1,uniform="cot")

    khung_tim_kiem = ctk.CTkEntry(
    tim_kiem_san_pham_da_chon_frame,
    placeholder_text="Tìm đồ uống đã chọn",
    corner_radius=50,
    border_color="#C9B296",
    border_width=2,
    width = 500,
    height = 35,
    font=("arial",15,"bold"),
    text_color="#2E1F15",
    placeholder_text_color="#2E1F15",
    fg_color = "#F5EBDC",
    bg_color= "#FFFFFF"
    )
    khung_tim_kiem.grid(row=0,column=0,sticky="ew",padx=(5,100))

    #TODO: sản phẩm đã chọn
    san_pham_da_chon_frame = ctk.CTkScrollableFrame(man_hinh_thanh_toan,fg_color="#FFFFFF")
    san_pham_da_chon_frame.grid(row =1 ,column=0,sticky="nsew")
    
    #chia thành 5 hàng,4 cột
    # for hang in range(5):
    #     san_pham_da_chon_frame.rowconfigure(hang,weight=1,uniform="hang")
    san_pham_da_chon_frame.rowconfigure(0,weight=1,uniform="hang")
    san_pham_da_chon_frame.columnconfigure(0,weight=1,uniform="cot")
    # san_pham_da_chon_frame.columnconfigure(1,weight=6,uniform="cot")
    # san_pham_da_chon_frame.columnconfigure(2,weight=4,uniform="cot")
    # san_pham_da_chon_frame.columnconfigure(3,weight=3,uniform="cot")
    # san_pham_da_chon_frame.columnconfigure(4,weight=3,uniform="cot")
    danh_muc_san_pham = []
    frame_san_pham_da_chon(danh_muc_san_pham, san_pham_da_chon_frame, man_hinh_nen)


    # # ô số lượng sản phẩm(tạo khung để căn vị trí các button) 
    # so_luong_san_pham_frame = tk.Frame(san_pham_da_chon_frame,bg="#FFFFFF")
    # so_luong_san_pham_frame.columnconfigure(0,weight=1,uniform="cot")
    # so_luong_san_pham_frame.rowconfigure(0,weight=1,uniform="hang")
    # so_luong_san_pham_frame.grid(row=0,column=1)
    #     #khung nhập số lượng sản phẩm
    # so_luong = tk.StringVar(value=1)
    # so_luong_san_pham_entry = ctk.CTkEntry(so_luong_san_pham_frame,
    #     corner_radius=1000,
    #     textvariable=so_luong,
    #     justify = "center",
    #     width = 220,
    #     height =30,
    #     font=("arial",15,"bold"),
    #     text_color="#2E1F15",
    #     placeholder_text_color="#2E1F15",
    #     border_color="#8A4318",
    #     fg_color = "#FFFFFF",
    #     bg_color= "#FFFFFF"
    #     )

    # tang_san_pham_button = ctk.CTkButton(
    #     so_luong_san_pham_frame,
    #     text="➕",
    #     width=16,
    #     height=16,
    #     fg_color = "#FFFFFF",
    #     bg_color= "#FFFFFF",
    #     corner_radius=8,
    #     font=("arial",10,"bold"),
    #     text_color="#2E1F15",
    #     )
    # tang_san_pham_button.place(relx=0.95,rely=0.5,anchor="e")

    # giam_san_pham_button = ctk.CTkButton(
    #     so_luong_san_pham_frame,
    #     text="➖",
    #     width=16,
    #     height=16,
    #     fg_color = "#FFFFFF",
    #     bg_color= "#FFFFFF",
    #     corner_radius=8,
    #     font=("arial",10,"bold"),
    #     text_color="#2E1F15"
    #     )
    # giam_san_pham_button.place(relx=0.05,rely=0.5,anchor="w")

    # so_luong_san_pham_entry.grid(row=0,column=0)

    # # giá sản phẩm đã lựa chọn
    # gia_san_pham_da_chon_label = ctk.CTkLabel(
    #     san_pham_da_chon_frame,
    #     text="35.000",
    #     font=("arial",15,"bold")
    #     )
    # gia_san_pham_da_chon_label.grid(row=0,column=2,sticky="nsew")

    # #nút option
    # option_button = ctk.CTkButton(
    #     san_pham_da_chon_frame,
    #     text ="●●●",
    #     corner_radius=15,
    #     width=30,
    #     height=30,
    #     font=("arial",8,"bold"),
    #     fg_color="#E8D8C3",
    #     text_color="#2E1F15",
    #     command= lambda :hien_thi_man_hinh_tuy_chon(man_hinh_nen)
    #     )
    # option_button.grid(row = 0,column =3)

    # #xóa sản phẩm button
    # xoa_san_pham_button = ctk.CTkButton(
    #     san_pham_da_chon_frame,
    #     text ="X",
    #     corner_radius=15,
    #     width=30,
    #     height=30,
    #     font=("arial",10,"bold"),
    #     fg_color="#E8D8C3",
    #     text_color="#2E1F15",
    #     )
    # xoa_san_pham_button.grid(row=0,column =4)
    # #tên sản phẩm 
    # ten_san_pham_da_chon_label = ctk.CTkLabel(
    #     san_pham_da_chon_frame,
    #     text ="1.Sữa tươi trân châu đường đen",
    #     font=("arial",15,"bold"),
    #     justify="left",
    #     anchor="w",
    #     wraplength=120
    #     )
    
    # ten_san_pham_da_chon_label.grid(row=0,column=0,sticky="w",padx=(5,0))



    #TODO: tính tiền
    tinh_tien_frame = tk.Frame(man_hinh_thanh_toan,bg="#FFFFFF")
    tinh_tien_frame.rowconfigure(0,weight=1,uniform="hang")
    tinh_tien_frame.columnconfigure(0,weight=4,uniform="cot")
    tinh_tien_frame.columnconfigure(1,weight=6,uniform="cot")
    tinh_tien_frame.grid(row=2,column=0,sticky="nsew")
    #tổng tiền

    #chức năng phụ
    chuc_nang_bo_sung_frame = tk.Frame(tinh_tien_frame,bg="#FFFFFF")
    chuc_nang_bo_sung_frame.rowconfigure(0,weight=1,uniform="hang")
    for cot in range(3):
        chuc_nang_bo_sung_frame.columnconfigure(cot,weight=1,uniform="cot")
    chuc_nang_bo_sung_frame.grid(row=0,column=0,sticky="nsew")
    #gio_hang
    gio_hang_button = ctk.CTkButton(
        chuc_nang_bo_sung_frame,
        text ="🛒",
        fg_color = "#FFFFFF",
        bg_color= "#FFFFFF",
        corner_radius=15,
        font=("arial",18,"bold"),
        text_color="#2E1F15",
        width =45,
        height =45,
        border_color="#C9B296",
        border_width=2
        )
    gio_hang_button.grid(row = 0,column=0,padx=(5,0))
    #ghi chú
    ghi_chu_button = ctk.CTkButton(
        chuc_nang_bo_sung_frame,
        text ="📖",
        fg_color = "#FFFFFF",
        bg_color= "#FFFFFF",
        corner_radius=15,
        font=("arial",18,"bold"),
        text_color="#2E1F15",
        width =45,
        height =45,
        border_color="#C9B296",
        border_width=2
        )
    ghi_chu_button.grid(row = 0,column=1,padx=(5,0))

    #giảm giá
    giam_gia_button = ctk.CTkButton(
        chuc_nang_bo_sung_frame,
        text ="🔖",
        fg_color = "#FFFFFF",
        bg_color= "#FFFFFF",
        corner_radius=15,
        font=("arial",18,"bold"),
        text_color="#2E1F15",
        width = 45,
        height = 45,
        border_color="#C9B296",
        border_width= 2
        )
    giam_gia_button.grid(row = 0,column = 2,padx=(5,0))

    #khung tổng tiền(1 hàng 4 cột)
    tong_tien_frame = tk.Frame(tinh_tien_frame,bg="#FFFFFF")
    tong_tien_frame.rowconfigure(0,weight=1,uniform="hang")
    tong_tien_frame.columnconfigure(0,weight=3,uniform="cot")
    tong_tien_frame.columnconfigure(1,weight=4,uniform="cot")
    tong_tien_frame.columnconfigure(2,weight=2,uniform="cot")
    tong_tien_frame.columnconfigure(3,weight=4,uniform="cot")
    tong_tien_frame.grid(row=0,column=1,sticky="nsew")

    #label chữ tổng tiền
    tong_tien_label = ctk.CTkLabel(
        tong_tien_frame,
        text ="Tổng tiền",
        font=("arial",13,"bold")
        )
    tong_tien_label.grid(row = 0, column = 1,sticky="nsew")

    #label tổng số cốc 
    tong_so_coc_label = ctk.CTkLabel(
        tong_tien_frame,
        width = 25,
        height =25,
        corner_radius=12,
        border_color="#C9B296",
        border_width=2,
        text ="1",
        font=("arial",13,"bold")
        )
    tong_so_coc_label.grid(row = 0, column = 2)

    #label tổng số tiền 
    tong_so_tien_label = ctk.CTkLabel(
        tong_tien_frame,
        text ="35.000",
        font=("arial",20,"bold")
        )
    tong_so_tien_label.grid(row = 0,column=3,sticky="nsew")

    #TODO: thanh_toan(1 hàng ,2 cột)
    thanh_toan_frame = tk.Frame(man_hinh_thanh_toan,bg="#FFFFFF")
    thanh_toan_frame.rowconfigure(0,weight=1,uniform="hang")
    thanh_toan_frame.columnconfigure(0,weight=4,uniform="cot")
    thanh_toan_frame.columnconfigure(1,weight=7,uniform="cot")
    thanh_toan_frame.grid(row=3,column=0,sticky="nsew",pady=(0,15))
    

    #Tạm tính:
    tam_tinh_button =ctk.CTkButton(
        thanh_toan_frame,
        fg_color="#FFFFFF",
        text="🧾 Tạm tính",
        font=("arial",13,"bold"),
        border_color="#8A4318",
        border_width=2,
        text_color="#8A4318",
        corner_radius=100
        )
    tam_tinh_button.grid(row =0 ,column =0,sticky="nsew",padx=5,pady=(0,15))

    #Thanh toán:
    thanh_toan_button =ctk.CTkButton(
        thanh_toan_frame,
        text="Thanh toán",
        font=("arial",13,"bold"),
        text_color="#FFFFFF",
        fg_color="#8A4318",
        corner_radius=100
    )
    thanh_toan_button.grid(row =0 ,column =1,sticky="nsew",padx=5,pady=(0,15))

    #hàm để chuyển dữ liệu sang màn thanh toán
    def them_do_uong(do_uong):
        danh_muc_san_pham.append(do_uong)
        frame_san_pham_da_chon(danh_muc_san_pham,san_pham_da_chon_frame, man_hinh_nen)
        
    return them_do_uong
    