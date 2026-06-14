"""
====================================================
PHÂN TÍCH THIẾT KẾ (CLEAN CODE & DEBUGGING)
====================================================

1. Refactoring Plan

- Đặt tên biến và hàm theo chuẩn PEP8
- Mỗi hàm chỉ làm một nhiệm vụ
- Viết docstring cho tất cả hàm
- Tách hàm phụ calculate_total_revenue()
- Tách hàm tìm vé find_ticket_by_id()

----------------------------------------------------

2. Logging Strategy

Tên file:
    arena_tickets.log

Format:

%(asctime)s - %(levelname)s - %(message)s

Ví dụ:

2026-06-04 10:10:15,123 - INFO - User viewed ticket list.

----------------------------------------------------

3. Debugging Revenue

Lỗi logic cũ:

for ticket in tickets:
    revenue += ticket["price"]

Lỗi:
    Vé Cancelled vẫn bị cộng doanh thu.

Sửa:

for ticket in tickets:
    if ticket["status"] == "Booked":
        revenue += ticket["price"]

====================================================
"""

import logging

# ==================================================
# LOGGING CONFIG
# ==================================================

logging.basicConfig(
    filename="arena_tickets.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ==================================================
# DATA
# ==================================================

ticket_db = [
    {
        "ticket_id": "T01",
        "buyer_name": "Nguyen Van A",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 1)
    },
    {
        "ticket_id": "T02",
        "buyer_name": "Tran Thi B",
        "price": 300.0,
        "status": "Cancelled",
        "seat": ("B", 5)
    },
    {
        "ticket_id": "T03",
        "buyer_name": "Le Van C",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 2)
    }
]

# ==================================================
# HELPER FUNCTIONS
# ==================================================

def find_ticket_by_id(
    tickets,
    ticket_id
):
    """
    Tìm vé theo ID.
    """

    for index, ticket in enumerate(tickets):

        if ticket["ticket_id"] == ticket_id:
            return index

    return -1


def calculate_total_revenue(
    ticket_list
):
    """
    Tính doanh thu hợp lệ.
    Chỉ cộng vé Booked.
    """

    revenue = 0.0

    for ticket in ticket_list:

        try:

            if ticket["status"] == "Booked":
                revenue += ticket["price"]

        except KeyError:
            continue

    return revenue


# ==================================================
# FEATURE 1
# ==================================================

def display_tickets(
    tickets
):
    """
    Hiển thị danh sách vé.
    """

    if not tickets:

        print(
            "Hiện chưa có vé nào trong hệ thống."
        )

        return

    print("\n--- DANH SÁCH VÉ ---")

    print(
        f"{'Mã Vé':<8} | "
        f"{'Tên Khách Hàng':<20} | "
        f"{'Giá Vé':<10} | "
        f"{'Chỗ Ngồi':<10} | "
        f"Trạng Thái"
    )

    print("-" * 65)

    for ticket in tickets:

        try:

            seat = ticket["seat"]

            status = ticket["status"]

            if status == "Cancelled":
                status += " [ĐÃ HỦY]"

            print(
                f"{ticket['ticket_id']:<8} | "
                f"{ticket['buyer_name']:<20} | "
                f"{ticket['price']:<10} | "
                f"{seat[0]}-{seat[1]:<8} | "
                f"{status}"
            )

        except KeyError as error:

            print(
                "Lỗi: Một vé đang bị thiếu dữ liệu, vui lòng kiểm tra lại."
            )

            logging.error(
                f"Missing key while displaying ticket: {error}"
            )

    logging.info(
        "User viewed ticket list."
    )


# ==================================================
# FEATURE 2
# ==================================================

def book_ticket(
    tickets
):
    """
    Đặt vé mới.
    """

    print("\n--- ĐẶT VÉ MỚI ---")

    ticket_id = input(
        "Nhập mã vé: "
    ).strip().upper()

    if find_ticket_by_id(
        tickets,
        ticket_id
    ) != -1:

        print(
            f"Lỗi: Mã vé {ticket_id} đã tồn tại."
        )

        logging.warning(
            f"Duplicate ticket ID entered: {ticket_id}"
        )

        return

    buyer_name = input(
        "Nhập tên khách hàng: "
    )

    while True:

        try:

            price = float(
                input(
                    "Nhập giá vé: "
                )
            )

            if price <= 0:

                print(
                    "Giá vé phải lớn hơn 0. Vui lòng nhập lại."
                )

                continue

            break

        except ValueError:

            print(
                "Giá vé phải là số. Vui lòng nhập lại."
            )

            logging.warning(
                "Invalid price input while booking ticket"
            )

    row = input(
        "Nhập khu vực ghế: "
    ).upper()

    while True:

        try:

            seat_number = int(
                input(
                    "Nhập số ghế: "
                )
            )

            break

        except ValueError:

            print(
                "Số ghế phải là số nguyên. Vui lòng nhập lại."
            )

    seat = (
        row,
        seat_number
    )

    tickets.append(
        {
            "ticket_id": ticket_id,
            "buyer_name": buyer_name,
            "price": price,
            "status": "Booked",
            "seat": seat
        }
    )

    print(
        f"Thành công: Đã đặt vé {ticket_id} cho khách hàng {buyer_name}."
    )

    logging.info(
        f"Booked new ticket {ticket_id} for {buyer_name}"
    )


# ==================================================
# FEATURE 3
# ==================================================

def change_seat(
    tickets
):
    """
    Đổi chỗ ngồi.
    """

    print("\n--- ĐỔI CHỖ NGỒI ---")

    ticket_id = input(
        "Nhập mã vé cần đổi chỗ: "
    ).strip().upper()

    index = find_ticket_by_id(
        tickets,
        ticket_id
    )

    if index == -1:

        print(
            f"Không tìm thấy vé mang mã {ticket_id}."
        )

        logging.warning(
            f"Change seat failed - Ticket {ticket_id} not found"
        )

        return

    new_row = input(
        "Nhập khu vực ghế mới: "
    ).upper()

    while True:

        try:

            new_number = int(
                input(
                    "Nhập số ghế mới: "
                )
            )

            break

        except ValueError:

            print(
                "Số ghế phải là số nguyên. Vui lòng nhập lại."
            )

    tickets[index]["seat"] = (
        new_row,
        new_number
    )

    print(
        f"Thành công: Đã đổi chỗ vé {ticket_id} sang {new_row}-{new_number}."
    )

    logging.info(
        f"Seat changed for ticket {ticket_id} to {new_row}-{new_number}"
    )


# ==================================================
# FEATURE 4
# ==================================================

def cancel_ticket(
    tickets
):
    """
    Hủy vé.
    """

    print("\n--- HỦY VÉ ---")

    ticket_id = input(
        "Nhập mã vé cần hủy: "
    ).strip().upper()

    index = find_ticket_by_id(
        tickets,
        ticket_id
    )

    if index == -1:

        print(
            f"Không tìm thấy vé mang mã {ticket_id}."
        )

        logging.warning(
            f"Cancel ticket failed - Ticket {ticket_id} not found"
        )

        return

    if tickets[index]["status"] == "Cancelled":

        print(
            f"Vé {ticket_id} đã ở trạng thái Cancelled trước đó."
        )

        return

    tickets[index]["status"] = "Cancelled"

    print(
        f"Thành công: Vé {ticket_id} đã được hủy."
    )

    logging.warning(
        f"Ticket {ticket_id} has been cancelled."
    )


# ==================================================
# FEATURE 5
# ==================================================

def calculate_revenue(
    tickets
):
    """
    Báo cáo doanh thu.
    """

    print(
        "\n--- BÁO CÁO DOANH THU ---"
    )

    booked_count = 0
    cancelled_count = 0

    for ticket in tickets:

        try:

            if ticket["status"] == "Booked":
                booked_count += 1

            else:
                cancelled_count += 1

        except KeyError as error:

            print(
                "Lỗi: Một vé đang bị thiếu dữ liệu doanh thu."
            )

            logging.error(
                f"Missing key while calculating revenue: {error}"
            )

    revenue = calculate_total_revenue(
        tickets
    )

    print(
        f"Tổng số vé đã đặt: {booked_count}"
    )

    print(
        f"Tổng số vé đã hủy: {cancelled_count}"
    )

    print(
        f"Tổng doanh thu hợp lệ: {revenue}"
    )

    logging.info(
        f"Revenue report generated. Total: {revenue}"
    )


# ==================================================
# MAIN
# ==================================================

if __name__ == "__main__":

    while True:

        print(
            "\n=== HỆ THỐNG QUẢN LÝ VÉ RIKKEI ESPORTS ==="
        )

        print(
            "1. Xem danh sách vé đã bán"
        )
        print(
            "2. Đặt vé mới"
        )
        print(
            "3. Đổi chỗ ngồi"
        )
        print(
            "4. Hủy vé"
        )
        print(
            "5. Báo cáo doanh thu"
        )
        print(
            "6. Thoát chương trình"
        )

        choice = input(
            "\nChọn chức năng (1-6): "
        )

        if choice == "1":
            display_tickets(ticket_db)

        elif choice == "2":
            book_ticket(ticket_db)

        elif choice == "3":
            change_seat(ticket_db)

        elif choice == "4":
            cancel_ticket(ticket_db)

        elif choice == "5":
            calculate_revenue(ticket_db)

        elif choice == "6":

            logging.info(
                "Ticket management system closed."
            )

            print(
                "Cảm ơn bạn đã sử dụng hệ thống quản lý vé Rikkei Esports."
            )

            break

        else:
            print(
                "Lựa chọn không hợp lệ."
            )