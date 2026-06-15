def clock_in(atendances):
    input_ID  = input("Nhập mã nhân viên: ").upper().strip()
    check_id = False
    for atend in atendances:
        if atend['id'] == input_ID:
            check_id = True
            break
    if check_id :
        print("Mã nhân viên đã tồn tại")
        return 
    input_name = input("Nhập tên nhân viên: ").strip().title()
    input_clock_in = input("Nhập giờ vào (HH:MM): ")
    new_dict = {
        'id':input_ID,
        'name':input_name,
        'times':(input_clock_in,None)
    }
    atendances.append(new_dict)
    print(f"Thành công: Đã ghi nhận {input_ID} chấm công vào lúc {input_clock_in}")

def clock_out(atendances):
    input_ID  = input("Nhập mã nhân viên: ").upper().strip()
    check_id_out = False
    for i, atend in enumerate(atendances):
        if atend['id'] == input_ID:
            check_id_out = True
            index = i
            break
    if not check_id_out:
        print(f"Không tìm thấy nhân viên có mã {input_ID}")
        return
    input_clock_out = input("Nhập giờ ra (HH:MM): ")
    atendances[index]['times'] = list(atendances[index]['times'])
    atendances[index]['times'][1] = input_clock_out
    atendances[index]['times'] = tuple(atendances[index]['times'])
    print("Cập nhật giờ ra thành công")

