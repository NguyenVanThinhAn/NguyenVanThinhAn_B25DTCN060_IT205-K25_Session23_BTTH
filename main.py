from hrm_package.__init__ import (display_records,clock_in,clock_out,evaluate_flex_time)
from data.emp_data import attendance_book as emps_data

while True:
    select = input("""
=== HỆ THỐNG CHẤM CÔNG RIKKEI (FLEX-TIME) ===
1. Xem bảng chấm công ngày
2. Chấm công Vào (Clock-in)
3. Chấm công Ra (Clock-out)
4. Đánh giá vi phạm
5. Thoát chương trình 
================================================= 
Chọn chức năng (1-5): """)
    
    match select:
        case "1":
            display_records(emps_data)
        case "2":
            clock_in(emps_data)
        case "3":
            clock_out(emps_data)
        case "4":
            evaluate_flex_time(emps_data)
        case "5":
            print("Đã thoát chương trình")
            break
        