from logic import ket_noi
from models import DoUong
def hien_thi_do_uong_logic():
    conn = ket_noi()
    cursor = conn.cursor()
    cursor.execute("select * from do_uong") # lấy dữ liệu từ bảng đồ uống
    data = cursor.fetchall()
    data = [ DoUong(do_uong[0],do_uong[1],do_uong[2],do_uong[3]) for do_uong in data]
    conn.commit()
    conn.close()
    return data
    