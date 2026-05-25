# Phân tích:
# INPUT:
#   - raw_data (str): chuỗi thô từ hệ thống CRM cũ
#     Cấu trúc: "ID; Họ tên; SĐT; Phòng ban | ID; Họ tên; SĐT; Phòng ban | ..."
#     Vấn đề: khoảng trắng thừa, chữ hoa/thường lẫn lộn, SĐT có dấu "-" hoặc chứa chữ
#   - choice (str): lựa chọn menu người dùng nhập (kỳ vọng "1"–"4")
#   - search_id (str): mã nhân viên cần tìm (có thể có khoảng trắng, chữ thường)
#
# OUTPUT:
#   - Chức năng 1: in nguyên chuỗi raw_data
#   - Chức năng 2: bảng báo cáo ID | HỌ TÊN | SỐ ĐIỆN THOẠI | PHÒNG BAN
#   - Chức năng 3: thông tin nhân viên tìm được hoặc "Không tìm thấy nhân viên"
#   - Chức năng 4: thoát chương trình
#   - Nhập sai: "Lựa chọn không hợp lệ, vui lòng nhập lại!"
#
# ĐỀ XUẤT GIẢI PHÁP:
#   - Dùng .strip().split("|") để tách từng nhân viên
#   - Dùng .split(";") để tách 4 trường trong mỗi nhân viên
#   - .strip().upper() cho ID và phòng ban; .strip().title() cho họ tên
#   - SĐT: .replace("-", "") để xóa dấu gạch, .isdigit() để kiểm tra hợp lệ
#     Hợp lệ -> che 6 số đầu bằng "*"; không hợp lệ -> "Invalid Format"
#   - Tìm kiếm: .strip().upper() đầu vào để khớp với ID đã chuẩn hóa
#   - Dùng vòng lặp while True + if/elif/else để duy trì menu
#
# PSEUDOCODE:
#   FUNCTION parse_employees():
#       records <- raw_data.strip().split("|")
#       FOR mỗi record:
#           fields <- record.split(";")
#           emp_id     <- fields[0].strip().upper()
#           name       <- fields[1].strip().title()
#           raw_phone  <- fields[2].strip()
#           department <- fields[3].strip().upper()
#           cleaned    <- raw_phone.replace("-", "")
#           NẾU cleaned.isdigit(): phone <- "******" + cleaned[6:]
#           NGƯỢC LẠI            : phone <- "Invalid Format"
#           Thêm dict vào danh sách
#       RETURN danh sách nhân viên
#
#   VÒNG LẶP CHÍNH:
#       Hiển thị menu
#       choice <- input()
#       "1" -> in raw_data
#       "2" -> gọi parse_employees(), in bảng báo cáo căn lề f-string
#       "3" -> nhập mã tìm kiếm, .strip().upper(), duyệt danh sách so khớp
#       "4" -> thoát
#       else -> thông báo lỗi, tiếp tục vòng lặp

# Dữ liệu thô: mỗi nhân viên phân cách bởi "|", các trường bởi ";"
# Cấu trúc: ID ; Họ tên ; Số điện thoại ; Phòng ban
raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "


def parse_employees():
    """Tách và chuẩn hóa toàn bộ nhân viên từ raw_data, trả về danh sách dict."""
    employees = []
    # Tách từng nhân viên theo dấu "|"
    records = raw_data.strip().split("|")

    for record in records:
        # Tách 4 trường của mỗi nhân viên theo dấu ";"
        fields = record.split(";")

        emp_id     = fields[0].strip().upper()    # ID: viết hoa toàn bộ
        name       = fields[1].strip().title()    # Họ tên: viết hoa đầu mỗi từ
        raw_phone  = fields[2].strip()
        department = fields[3].strip().upper()    # Phòng ban: viết hoa toàn bộ

        # Xử lý số điện thoại: xóa dấu "-" trước khi kiểm tra
        cleaned_phone = raw_phone.replace("-", "")

        if cleaned_phone.isdigit():
            # Hợp lệ: che 6 số đầu bằng dấu *
            phone_display = "*" * 6 + cleaned_phone[6:]
        else:
            # Chứa ký tự không phải số → định dạng không hợp lệ
            phone_display = "Invalid Format"

        employees.append({
            "id":         emp_id,
            "name":       name,
            "phone":      phone_display,
            "department": department
        })

    return employees


def show_menu():
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")
    print("=" * 38)


def feature_1():
    # In toàn bộ chuỗi raw_data để HR kiểm tra dữ liệu gốc
    print("\nChuỗi dữ liệu gốc:")
    print(raw_data)


def feature_2():
    employees = parse_employees()
    # In báo cáo dạng bảng, căn lề bằng f-string
    print("\n" + "=" * 60)
    print(f"{'ID':<12} {'HỌ TÊN':<18} {'SỐ ĐIỆN THOẠI':<16} {'PHÒNG BAN'}")
    print("-" * 60)
    for emp in employees:
        print(f"{emp['id']:<12} {emp['name']:<18} {emp['phone']:<16} {emp['department']}")
    print("=" * 60)


def feature_3():
    # Chuẩn hóa đầu vào tìm kiếm: xóa khoảng trắng và viết hoa để so sánh
    search_id = input("\nNhập mã nhân viên cần tìm: ").strip().upper()
    employees = parse_employees()

    found = None
    for emp in employees:
        if emp["id"] == search_id:
            found = emp
            break

    if found:
        print("\n--- KẾT QUẢ TÌM KIẾM ---")
        print(f"ID              : {found['id']}")
        print(f"Họ tên          : {found['name']}")
        print(f"Số điện thoại   : {found['phone']}")
        print(f"Phòng ban       : {found['department']}")
    else:
        print("Không tìm thấy nhân viên")


# Vòng lặp chính, duy trì menu hoạt động liên tục
while True:
    show_menu()
    choice = input("Nhập lựa chọn (1-4): ").strip()

    if choice == "1":
        feature_1()
    elif choice == "2":
        feature_2()
    elif choice == "3":
        feature_3()
    elif choice == "4":
        print("Thoát chương trình")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")