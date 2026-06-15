from .data_util import get_data_index

def clock_in(records):
    id_in = None
    name_in = None
    time_in = None

    while True:
        id_in = input("Nhập mã nhân viên: ").strip().upper()
        if not id_in:
            print("Mã nhân viên không được để trống")
        break

    data_index = get_data_index(records,id_in)
    if data_index >= 0:
        print("Lỗi, người dùng đã tồn tại")
        return False
    
    while True:
        name_in = input("Nhập tên nhân viên: ").strip().title()
        if not name_in:
            print("Tên nhân viên không được để trống")
        break

    while True:
        time_in = input("Nhập giờ vào: ").strip()
        if not time_in:
            print("thời gian không được để trống")
        break
    time_in = (time_in,None)

    records.append({"id": id_in, "name": name_in, "times": time_in})

def clock_out(records):
    id_in = None
    time_in = None

    while True:
        id_in = input("Nhập mã nhân viên: ").strip().upper()
        if not id_in:
            print("Mã nhân viên không được để trống")
        break

    data_index = get_data_index(records,id_in)
    if data_index < 0:
        print("Lỗi, người dùng không tồn tại")
        return False
    
    while True:
        time_in = input("Nhập giờ ra: ").strip()
        if not time_in:
            print("thời gian không được để trống")
        break

    records[data_index]["times"] = (records[data_index]["times"][0],time_in)