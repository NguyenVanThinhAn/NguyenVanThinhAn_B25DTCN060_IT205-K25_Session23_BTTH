from .data_util import get_data_index
from datetime import (datetime,timedelta)

def evaluate_flex_time(records):
    time_format = "%H:%M"
    min_entry_time = datetime.strptime("10:00",time_format)
    id_in = None

    while True:
        id_in = input("Nhập mã nhân viên: ").strip().upper()
        if not id_in:
            print("Mã nhân viên không được để trống")
        break

    data_index = get_data_index(records,id_in)
    if data_index < 0:
        print("Lỗi, người dùng không tồn tại")
        return False
    
    work_time_raw = records[data_index]["times"]

    if not work_time_raw[1]:
        print(f"{id_in} - Đang làm việc")
        return False

    work_in = datetime.strptime(work_time_raw[0],time_format)
    work_out = datetime.strptime(work_time_raw[1],time_format)

    if work_in > min_entry_time:
        print(f"{id_in} - Vi phạm: Đến muộn quá 90 phút.")
        return True
    else:
        if (work_out - work_in) < timedelta(hours=9):
            print(f"{id_in} - Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ.")
            return True
        print(f"{id_in} - Hợp lệ: Hoàn thành ca làm việc.")
        return True
