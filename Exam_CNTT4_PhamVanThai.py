manage_student = [
    {
        'student_id': 'SV001',
        'full_name': 'Nguyen Van A',
        'score_management': (8.5, 7.0, 9.0, 8.17),
        'rank_student': 'Giỏi'
    }
]


def calculate_rank(avg_score):
    if avg_score >= 8:
        return "Giỏi"
    elif avg_score >= 7:
        return "Khá"
    elif avg_score >= 5:
        return "Trung Bình"
    return "Yếu"


def read_all_student(student_list):
    if not student_list:
        print("Danh sách sinh viên trống")
        return

    print("\n--- Danh sách sinh viên hiện có trong hệ thống ---")
    print(f"{'STT':<5} | {'Mã sinh viên':<15} | {'Họ và tên':<20} | {'Toán':<10} | {'Lý':<10} | {'Hóa':<10} | {'TB':<10} | {'Xếp loại'}")
    print("-" * 110)

    for index, student in enumerate(student_list, start=1):
        math_score, physic_score, chemis_score, avg_score = student['score_management']

        print(
            f"{index:<5} | "
            f"{student['student_id']:<15} | "
            f"{student['full_name']:<20} | "
            f"{math_score:<10.2f} | "
            f"{physic_score:<10.2f} | "
            f"{chemis_score:<10.2f} | "
            f"{avg_score:<10.2f} | "
            f"{student['rank_student']}"
        )

    print("-" * 110)

def input_score(subject):
    while True:
        try:
            score = float(input(f"Nhập điểm {subject}: ").strip())
            if 0 <= score <= 10:
                return score
            print("Điểm phải nằm trong khoảng 0-10")
        except ValueError:
            print("Vui lòng nhập số hợp lệ")

def add_student(student_list):
    student_id = input("Nhập mã sinh viên: ").strip()

    if not student_id:
        print("Mã sinh viên không được để trống")
        return

    for student in student_list:
        if student['student_id'] == student_id:
            print("Mã sinh viên đã tồn tại")
            return

    full_name = input("Nhập họ tên sinh viên: ").strip()
    if not full_name:
        print("Tên không được để trống")
        return
    math_score = input_score("Toán")
    physic_score = input_score("Lý")
    chemis_score = input_score("Hóa")
    avg_score = round((math_score + physic_score + chemis_score) / 3,2)
    rank_student = calculate_rank(avg_score)
    new_student = {
        'student_id': student_id,
        'full_name': full_name,
        'score_management': (
            math_score,
            physic_score,
            chemis_score,
            avg_score
        ),
        'rank_student': rank_student
    }

    student_list.append(new_student)

    print("Thêm sinh viên thành công")


def update_student(student_list):
    student_id = input("Nhập mã sinh viên cần cập nhật: ").strip()

    for student in student_list:

        if student['student_id'] == student_id:

            math_score = input_score("Toán")
            physic_score = input_score("Lý")
            chemis_score = input_score("Hóa")

            avg_score = round((math_score + physic_score + chemis_score) / 3,2)

            student['score_management'] = (
                math_score,
                physic_score,
                chemis_score,
                avg_score
            )
            student['rank_student'] = calculate_rank(avg_score)

            print("Cập nhật thành công")
            return

    print("Không tìm thấy sinh viên")


def remove_student(student_list):
    student_id = input("Nhập mã sinh viên cần xóa: ").strip()

    for student in student_list:

        if student['student_id'] == student_id:

            confirm = input(
                "Bạn chắc chắn muốn xóa? (y/n): "
            ).strip().lower()

            if confirm == "y":
                student_list.remove(student)
                print("Đã xóa thành công")

            return

    print("Không tìm thấy sinh viên")


def search_student(student_list):
    student_id = input("Nhập mã sinh viên cần tìm: ").strip()
    for student in student_list:

        if student['student_id'] == student_id:

            math_score, physic_score, chemis_score, avg_score = \
                student['score_management']

            print("\nThông tin sinh viên")
            print("-" * 60)

            print(f"Mã SV: {student['student_id']}")
            print(f"Họ tên: {student['full_name']}")
            print(f"Toán: {math_score}")
            print(f"Lý: {physic_score}")
            print(f"Hóa: {chemis_score}")
            print(f"TB: {avg_score}")
            print(f"Xếp loại: {student['rank_student']}")
            print("-" * 60)
            return

    print("Không tìm thấy sinh viên")


def report_student(student_list):
    count_good = 0
    count_pretty = 0
    count_average = 0
    count_weak = 0

    for student in student_list:
        if student['rank_student'] == "Giỏi":
            count_good += 1
        elif student['rank_student'] == "Khá":
            count_pretty += 1
        elif student['rank_student'] == "Trung Bình":
            count_average += 1
        else:
            count_weak += 1

    print("\n--- Thống kê học lực ---")

    print(f"SV Giỏi       : {count_good}")
    print(f"SV Khá        : {count_pretty}")
    print(f"SV Trung Bình : {count_average}")
    print(f"SV Yếu        : {count_weak}")


def main():
    while True:

        choice = input("""
---- Quản lý sinh viên ----
1. Hiển thị danh sách sinh viên
2. Tiếp nhận sinh viên
3. Cập nhật kết quả học tập
4. Xóa sinh viên
5. Tìm kiếm sinh viên
6. Thống kê học lực
7. Thoát

Mời bạn nhập yêu cầu:
""")

        match choice:

            case "1":
                read_all_student(manage_student)

            case "2":
                add_student(manage_student)

            case "3":
                update_student(manage_student)

            case "4":
                remove_student(manage_student)

            case "5":
                search_student(manage_student)

            case "6":
                report_student(manage_student)

            case "7":
                print("Thoát chương trình")
                break

            case _:
                print("Lựa chọn không hợp lệ")


main()

