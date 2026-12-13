import customtkinter as ctk
from models import DoUong
from logic.xu_ly_chung import lay_data

def lay_do_uong_da_phan_loai(loai:int):
    if loai == 1:
        cau_truy_van = f"select * from do_uong " #lấy theo loại
    else:
        cau_truy_van =f"select * from do_uong where loai = {loai}"
    do_uong_da_phan_loai = lay_data(cau_truy_van)
    do_uong_da_phan_loais = [ DoUong(do_uong["ID"],do_uong["ten"],do_uong["gia"],do_uong["loai"]) for do_uong in do_uong_da_phan_loai ] #tạo o
    return do_uong_da_phan_loais