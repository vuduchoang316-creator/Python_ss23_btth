from datetime import datetime,timedelta
limit_time = datetime.strptime("10:00", "%H:%M")
def evaluate_flex_time(atendances):
    for atend in atendances:
        atend['times'] = list(atend['times'])
        if not atend['times'][1]:
            continue
        clock_in = datetime.strptime(atend['times'][0], '%H:%M')
        clock_out = datetime.strptime(atend['times'][1],'%H:%M')
        if clock_in > limit_time:
            print(f"Nhân viên {atend['id']}- Vi phạm : Đến muộn quá 90 phút")

        if clock_out - clock_in < timedelta(hours=9):
            print(f"{atend['id']} - Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ.")
            
        print(f"{atend['id']} - Hợp lệ: Hoàn thành ca làm việc")
