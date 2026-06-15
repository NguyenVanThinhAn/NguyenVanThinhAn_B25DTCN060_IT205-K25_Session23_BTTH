import tabulate

def display_records(records):
    view_table = []
    for data in records:
        time_out = data["times"][1] if data["times"][1] != None else "[Đang làm việc]"
        view_table.append([data["id"],data["name"],data["times"][0],time_out])
    
    print(tabulate.tabulate(view_table,headers=["Mã NV","Tên Nhân Viên ","Giờ Vào","Giờ Ra"]))