import datetime

def evaluate_flex_time(attendance_book):
    for record in attendance_book:
        in_time, out_time = record["times"]
        if not out_time:
            print(f"{record['id']} - {record['name']} -> Chưa chấm công ra.")
            continue

        in_dt = datetime.datetime.strptime(in_time, "%H:%M")
        out_dt = datetime.datetime.strptime(out_time, "%H:%M")

        if in_dt > datetime.datetime.strptime("10:00", "%H:%M"):
            print(f"{record['id']} - Vi phạm: Đến muộn quá 90 phút.")
        else:
            work_time = out_dt - in_dt
            if work_time < datetime.timedelta(hours=9):
                print(f"{record['id']} - Vi phạm: Về sớm, chưa đủ 9 tiếng.")
            else:
                print(f"{record['id']} - Hợp lệ: Hoàn thành ca làm việc.")