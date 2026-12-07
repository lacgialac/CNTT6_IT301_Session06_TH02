FREE = "."
TAKEN = "X"


def make_hall(rows, cols):
    return [[FREE] * cols for _ in range(rows)]


def make_sample_hall():
    hall = make_hall(5, 10)
    for name in ["A3", "A4", "C5", "C6", "C7", "E1"]:
        row, col = parse_seat(name, hall)
        hall[row][col] = TAKEN
    return hall


def render(hall):
    lines = []
    for index, row in enumerate(hall):
        lines.append(chr(ord("A") + index) + "  " + " ".join(row))
    lines.append("   ======MÀN HÌNH=====")
    return "\n".join(lines)


def seat_name(row, col):
    return chr(ord("A") + row) + str(col + 1)


def parse_seat(text, hall):
    s = text.strip().upper()
    if len(s) < 2 or not s.isascii() or not s[0].isalpha() or not s[1:].isdigit():
        raise ValueError("Ghế không hợp lệ")
    row = ord(s[0]) - ord("A")
    col = int(s[1:]) - 1
    if row >= len(hall) or not 0 <= col < len(hall[0]):
        raise ValueError("Ghế ngoài phòng chiếu")
    return row, col


def book(hall, row, col):
    if hall[row][col] == TAKEN:
        raise ValueError(f"Ghế {seat_name(row, col)} đã có người đặt")
    hall[row][col] = TAKEN


def cancel(hall, row, col):
    if hall[row][col] == FREE:
        raise ValueError(f"Ghế {seat_name(row, col)} chưa được đặt")
    hall[row][col] = FREE


def free_count(hall):
    total = 0
    for row in hall:
        total += row.count(FREE)
    return total


def parse_people(text):
    s = text.strip()
    if not s.isascii() or not s.isdigit() or not 1 <= int(s) <= 10:
        raise ValueError("Số người phải là số nguyên từ 1 đến 10")
    return int(s)


def find_block(hall, k):
    for row_index, row in enumerate(hall):
        run = 0
        for col_index, cell in enumerate(row):
            if cell == FREE:
                run += 1
            else:
                run = 0
            if run == k:
                return seat_name(row_index, col_index - k + 1), seat_name(row_index, col_index)
    return None
