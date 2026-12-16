# import tkinter as tk
# from logic import ket_noi
# import sqlite3 
# def xoa_trang_menu(frame:tk.Frame):
#     for phan_tu in frame.winfo_children():
#         phan_tu.destroy()

# #hàm lấy dữ liệu theo bảng
# def lay_data(cau_truy_van:str):
#     conn = ket_noi()
#     conn.row_factory = sqlite3.Row
#     cursor = conn.cursor()
#     cursor.execute(cau_truy_van)
#     data = cursor.fetchall()
#     conn.close()
#     return data




import tkinter as tk
from logic import ket_noi
import sqlite3 
def xoa_trang_menu(frame:tk.Frame):
    for phan_tu in frame.winfo_children():
        phan_tu.destroy()

#hàm lấy dữ liệu theo bảng
def lay_data(cau_truy_van:str,tham_so=()):
    conn = ket_noi()
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute(cau_truy_van,tham_so)
    data = cursor.fetchall()
    conn.close()
    return data

#hàm lấy các nhóm thuộc tính (size, đường, đá, topping...) của một đồ uống để hiện ở màn hình tùy chọn
def lay_thuoc_tinh_do_uong(do_uong_id:int):
    #ưu tiên cấu hình riêng của món (bảng do_uong_thuoc_tinh), món nào chưa có thì dùng theo loại đồ uống (bảng loai_thuoc_tinh)
    nhom_thuoc_tinh = lay_data(
        "select t.* from do_uong_thuoc_tinh m join thuoc_tinh t on t.ID = m.thuoc_tinh_id "
        "where m.do_uong_id = ? order by m.thu_tu, t.ID",(do_uong_id,))
    if not nhom_thuoc_tinh:
        nhom_thuoc_tinh = lay_data(
            "select t.* from do_uong d join loai_thuoc_tinh l on l.loai_id = d.loai "
            "join thuoc_tinh t on t.ID = l.thuoc_tinh_id where d.ID = ? order by l.thu_tu, t.ID",(do_uong_id,))
    ket_qua = []
    for nhom in nhom_thuoc_tinh:
        if nhom["nguon"] == "topping": #nhóm topping lấy trực tiếp từ bảng topping
            lua_chon = lay_data("select ten, null as ngan, gia from topping order by ID")
        else:
            lua_chon = lay_data("select ten, ngan, gia from lua_chon_thuoc_tinh where thuoc_tinh_id = ? order by thu_tu, ID",(nhom["ID"],))
        ket_qua.append({
            "khoa":nhom["khoa"],
            "ten":nhom["ten"],
            "nhan":nhom["nhan"],
            "loai":nhom["loai_chon"],
            "mac_dinh":[] if nhom["loai_chon"] == "chon_nhieu" else nhom["mac_dinh"],
            "lua_chon":[{"ten":str(lc["ten"]),"ngan":str(lc["ngan"] or lc["ten"]),"gia":lc["gia"]} for lc in lua_chon]
        })
    return ket_qua



