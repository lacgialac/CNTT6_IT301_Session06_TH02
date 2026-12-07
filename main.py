import ghe_cgv as gc

MENU = """===== CGV VINCOM BÀ TRIỆU - PHÒNG 3 =====
1. Xem sơ đồ ghế
2. Đặt ghế
3. Hủy ghế
4. Tìm ghế ngồi cùng nhau
5. Thoát"""


def xem_so_do(hall):
    print(gc.render(hall))
    total = len(hall) * len(hall[0])
    print(f"Còn trống {gc.free_count(hall)}/{total} ghế")


def dat_ghe(hall):
    text = input("Ghế (ví dụ C5): ")
    row, col = gc.parse_seat(text, hall)
    gc.book(hall, row, col)
    print(f"Đã đặt ghế {gc.seat_name(row, col)}.")


def huy_ghe(hall):
    text = input("Ghế (ví dụ C5): ")
    row, col = gc.parse_seat(text, hall)
    gc.cancel(hall, row, col)
    print(f"Đã hủy ghế {gc.seat_name(row, col)}.")


def tim_ghe(hall):
    k = gc.parse_people(input("Số người: "))
    block = gc.find_block(hall, k)
    if block is None:
        print("Không còn đủ ghế liền nhau")
    else:
        print(f"Gợi ý: {block[0]} đến {block[1]}")


def main():
    hall = gc.make_sample_hall()
    while True:
        print(MENU)
        choice = input("Chọn chức năng (1-5): ").strip()
        try:
            if choice == "1":
                xem_so_do(hall)
            elif choice == "2":
                dat_ghe(hall)
            elif choice == "3":
                huy_ghe(hall)
            elif choice == "4":
                tim_ghe(hall)
            elif choice == "5":
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as e:
            print(f"Lỗi: {e}")
        print()


if __name__ == "__main__":
    main()
