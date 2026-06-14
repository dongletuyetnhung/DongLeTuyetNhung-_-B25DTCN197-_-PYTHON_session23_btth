def clock_in(attendance_book):
    emp_id = input("Nhập mã nhân viên: ")
    for record in attendance_book:
        if record["id"] == emp_id:
            print("Lỗi: Mã nhân viên đã tồn tại!")
            return
    name = input("Nhập tên nhân viên: ")
    in_time = input("Nhập giờ vào (HH:MM): ")
    attendance_book.append({"id": emp_id, "name": name, "times": (in_time, None)})
    print(f"Thành công: Đã ghi nhận {emp_id} chấm công vào lúc {in_time}!")

def clock_out(attendance_book):
    emp_id = input("Nhập mã nhân viên: ")
    out_time = input("Nhập giờ ra (HH:MM): ")
    for record in attendance_book:
        if record["id"] == emp_id:
            record["times"] = (record["times"][0], out_time)
            print(f"Thành công: Đã ghi nhận {emp_id} chấm công ra lúc {out_time}!")
            return
    print("Không tìm thấy nhân viên!")
