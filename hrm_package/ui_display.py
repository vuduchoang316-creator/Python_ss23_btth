from tabulate import tabulate


def display_record(atendanes):
    print("--- Bảng chấm công ---") 

    table = []
    for atend in atendanes:
        attend_list = [atend['id'],atend['name'],atend['times'][0],'[Đang làm việc]' if not atend['times'][1] else atend['times'][1]]
        table.append(attend_list)
    print(tabulate(table))