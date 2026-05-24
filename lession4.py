# nhập số lượng chi nhánh
branch_count = int(input("Nhập số lượng chi nhánh: "))
for branch in range(1, branch_count + 1):
    print(f"Chi nhánh {branch}:")

#mỗi chi nhánh có 2 lớp
    for room in range(1, 3):
        while True:
            student_count = int(input(f"Nhập số học viên đi học của lớp {room}: "))
            if student_count < 0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại.")
            else:
                break
        if student_count == 0:
            print("Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
        elif student_count >= 20:
            print(f"Chi nhánh {branch} - Lớp {room}:Lớp học ổn định")
        else:
            print(f"Chi nhánh {branch} - Lớp {room}:Lớp cần được nhắc nhở theo dõi")