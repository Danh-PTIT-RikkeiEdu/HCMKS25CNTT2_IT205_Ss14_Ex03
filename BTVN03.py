students = [
    {"student_id": "RA001", "name": "Nguyễn Văn A", "math_score": 8.5, "english_score": 7.0},
    {"student_id": "RA002", "name": "Trần Thị B", "math_score": 9.0, "english_score": 9.5}
]

def display_students(student_list):
    if not student_list:
        print("Danh sách học viên hiện đang trống.")
        return
    for index, student in enumerate(student_list, 1):
        print(f"{index}. Mã: {student['student_id']} | Tên: {student['name']} | Toán: {student['math_score']} | Anh: {student['english_score']}")

def validate_score(score_input):
    try:
        numeric_value = float(score_input)
    except Exception:
        return False
    if numeric_value < 0 or numeric_value > 10:
        return False
    return True

def find_student_by_id(student_list, student_id):
    student_id_normalized = student_id.strip().upper()
    for index, student in enumerate(student_list):
        if student.get('student_id', '').upper() == student_id_normalized:
            return index
    return None

def add_student(student_list):
    while True:
        student_id_input = input("Mã Học Viên: ").strip().upper()
        if student_id_input == "":
            print("Mã học viên không được để trống.")
            continue
        if find_student_by_id(student_list, student_id_input) is not None:
            print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
            continue
        break
    while True:
        name_input = input("Tên Học viên: ").strip()
        if name_input == "":
            print("Tên học viên không hợp lệ, vui lòng nhập lại.")
            continue
        name_input = name_input.title()
        break
    while True:
        math_score_input = input("Nhập Điểm Toán: ").strip()
        if not validate_score(math_score_input):
            print("Điểm không hợp lệ, phải là số từ 0 đến 10")
            continue
        math_score = float(math_score_input)
        break
    while True:
        english_score_input = input("Nhập Điểm Anh: ").strip()
        if not validate_score(english_score_input):
            print("Điểm không hợp lệ, phải là số từ 0 đến 10")
            continue
        english_score = float(english_score_input)
        break
    student_list.append({
        "student_id": student_id_input,
        "name": name_input,
        "math_score": math_score,
        "english_score": english_score
    })
    print("Thêm học viên thành công!")

def update_score(student_list):
    student_id_input = input("Nhập mã học viên cần cập nhật: ").strip().upper()
    student_index = find_student_by_id(student_list, student_id_input)
    if student_index is None:
        print(f"Không tìm thấy học viên mang mã {student_id_input}!")
        return
    while True:
        math_score_input = input("Nhập Điểm Toán mới: ").strip()
        if not validate_score(math_score_input):
            print("Điểm không hợp lệ, phải là số từ 0 đến 10")
            continue
        student_list[student_index]['math_score'] = float(math_score_input)
        break
    while True:
        english_score_input = input("Nhập Điểm Anh mới: ").strip()
        if not validate_score(english_score_input):
            print("Điểm không hợp lệ, phải là số từ 0 đến 10")
            continue
        student_list[student_index]['english_score'] = float(english_score_input)
        break
    print("Cập nhật điểm thành công!")

def get_rank(average_score):
    if average_score >= 8.0:
        return "Giỏi"
    if average_score >= 6.5:
        return "Khá"
    if average_score >= 5.0:
        return "Trung bình"
    return "Yếu"

def evaluate_students(student_list):
    if not student_list:
        print("Danh sách học viên hiện đang trống.")
        return
    for student in student_list:
        average_score = (student['math_score'] + student['english_score']) / 2
        rank = get_rank(average_score)
        print(f"Mã: {student['student_id']} | Tên: {student['name']} | ĐTB: {average_score:.2f} | Xếp loại: {rank}")

def main():
    while True:
        print("===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====")
        print("1. Hiển thị danh sách học viên")
        print("2. Thêm học viên mới")
        print("3. Cập nhật điểm thi theo mã học viên")
        print("4. Đánh giá học lực của toàn bộ học viên")
        print("5. Thoát chương trình")
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice not in {"1", "2", "3", "4", "5"}:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
            continue
        if choice == "1":
            display_students(students)
        elif choice == "2":
            add_student(students)
        elif choice == "3":
            update_score(students)
        elif choice == "4":
            evaluate_students(students)
        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break

main()
