"""Chương trình menu dòng lệnh đọc báo VnExpress. Chạy: python main.py"""
from doc_bao import Reader, visit, go_back, go_forward, history


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VNEXPRESS - ĐỌC BÁO =====")
    print("1. Xem bài đang đọc")
    print("2. Mở bài")
    print("3. Quay lại")
    print("4. Tiến tới")
    print("5. Xem lịch sử")
    print("6. Thoát")


def handle_history(reader):
    """Hiển thị menu phụ và in danh sách lịch sử quay lại hoặc tiến tới."""
    print("1. Lịch sử quay lại")
    print("2. Lịch sử tiến tới")
    sub_choice = input("Chọn loại lịch sử (1-2): ").strip()

    if sub_choice == "1":
        items = history(reader, "back")
        print("Lịch sử quay lại:", ", ".join(items) if items else "(trống)")
    elif sub_choice == "2":
        items = history(reader, "forward")
        print("Lịch sử tiến tới:", ", ".join(items) if items else "(trống)")
    else:
        print("Lỗi: Lựa chọn không hợp lệ")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    reader = Reader()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        try:
            if choice == "1":
                print(f"Đang đọc: {reader.current}")

            elif choice == "2":
                text = input("Mã bài: ")
                article_code = visit(reader, text)
                print(f"Đang đọc: {article_code}")

            elif choice == "3":
                article_code = go_back(reader)
                print(f"Đang đọc: {article_code}")

            elif choice == "4":
                article_code = go_forward(reader)
                print(f"Đang đọc: {article_code}")

            elif choice == "5":
                handle_history(reader)

            elif choice == "6":
                print("Thoát chương trình.")
                break

            else:
                print("Lỗi: Lựa chọn không hợp lệ")

        except ValueError as err:
            print(f"Lỗi: {err}")


if __name__ == "__main__":
    main()