student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]

def print_menu():
    print('''
===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====
1. Xem bảng điểm và học lực
2. Cập nhật điểm thi sinh viên
3. Báo cáo thống kê (Đỗ/Trượt)
4. Tìm sinh viên Thủ khoa
5. Thoát chương trình
======================================================''')

def calculate_average(student):
    return (student["math"] + student["physics"] + student["chemistry"]) / 3

def get_rank(avg_score):
    if avg_score >= 8.0:
        return "Giỏi"
    if avg_score >= 6.5:
        return "Khá"
    if avg_score >= 5.0:
        return "Trung bình"
    return "Yếu"

def display_grades(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    print("--- BẢNG ĐIỂM SINH VIÊN ---")
    for index, student in enumerate(records, start=1):
        avg = calculate_average(student)
        rank = get_rank(avg)
        print(f"{index}. [{student['student_id']}] {student['name']} | Toán: {student['math']:.1f} | Lý: {student['physics']:.1f} | Hóa: {student['chemistry']:.1f} | ĐTB: {avg:.2f} - {rank}")
    print("---------------------------")

def update_student_score(records):
    student_id = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()
    target_student = None
    for student in records:
        if student["student_id"] == student_id:
            target_student = student
            break
    if target_student == None:
        print(f"Không tìm thấy sinh viên mang mã {student_id} trong hệ thống!")
        return
    while True:
        choice = input("Chọn môn học (1-Toán, 2-Lý, 3-Hóa): ").strip()
        if choice == "1":
            field = "math"
            subject_name = "Toán"
            break
        elif choice == "2":
            field = "physics"
            subject_name = "Lý"
            break
        elif choice == "3":
            field = "chemistry"
            subject_name = "Hóa"
            break
        else:
            print("Lựa chọn môn học không hợp lệ. Vui lòng chọn từ 1 đến 3!")
    while True:
        try:
            score_input = float(input("Nhập điểm mới: "))
            if 0 <= score_input <= 10:
                new_score = score_input
                break
            print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")
        except ValueError:
            print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")
    target_student[field] = new_score
    print(f">> Đã cập nhật điểm {subject_name} của sinh viên '{target_student['name']}' thành {new_score:.1f}.")

def generate_report(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    total_students = len(records)
    pass_count = 0
    fail_count = 0
    for student in records:
        if calculate_average(student) >= 5.0:
            pass_count += 1
        else:
            fail_count += 1
    pass_rate = (pass_count / total_students) * 100
    fail_rate = (fail_count / total_students) * 100
    print("--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {total_students}")
    print(f"Số lượng qua môn (ĐTB >= 5.0): {pass_count} sinh viên (Chiếm {pass_rate:.2f}%)")
    print(f"Số lượng trượt (ĐTB < 5.0): {fail_count} sinh viên (Chiếm {fail_rate:.2f}%)")
    print("----------------------")

def find_valedictorian(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    valedictorian = records[0]
    max_avg = calculate_average(valedictorian)
    for student in records[1:]:
        current_avg = calculate_average(student)
        if current_avg > max_avg:
            max_avg = current_avg
            valedictorian = student
    print("--- VINH DANH THỦ KHOA ---")
    print(f" Sinh viên: {valedictorian['name']} (Mã: {valedictorian['student_id']})")
    print(f" Điểm Trung Bình: {max_avg:.2f}")
    print("Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!")
    print("--------------------------")

def main():
    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            display_grades(student_records)
        elif choice == "2":
            update_student_score(student_records)
        elif choice == "3":
            generate_report(student_records)
        elif choice == "4":
            find_valedictorian(student_records)
        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

main()