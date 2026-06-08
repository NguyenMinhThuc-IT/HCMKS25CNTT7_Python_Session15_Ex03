MAX_CAPACITY = 50  # Sức chứa tối đa của máy bay
available_seats = 50  # Số lượng ghế trống ban đầu
flight_revenue = 0.0  # Tổng doanh thu ban đầu
BASE_PRICE = 2000.0  # Giá vé cơ bản ($)

def get_validated_input(prompt: str, validation_type: str) -> int:
    """Yêu cầu người dùng nhập liệu, tự động bắt lỗi chữ, số âm và sai tùy chọn hạng vé.

    Args:
        prompt (str): Câu thông báo hiển thị cho người dùng nhập.
        validation_type (str): "quantity" để kiểm tra số lượng (> 0), 
                               "class" để kiểm tra hạng vé (chỉ chọn 1 hoặc 2).

    Returns:
        int: Giá trị số nguyên hợp lệ sau khi lọc bẫy.
    """
    while True:
        try:
            value = int(input(prompt))

            if validation_type == "quantity":
                
                if value <= 0:
                    print("Lỗi: Số lượng vé nhập vào phải lớn hơn 0.")
                    continue
                return value

            elif validation_type == "class":
                
                if value not in [1, 2]:
                    print("Lỗi: Hạng vé không hợp lệ. Vui lòng chỉ chọn 1 hoặc 2.")
                    continue
                return value

        except ValueError:
            print("Lỗi: Sai kiểu dữ liệu. Vui lòng nhập một số nguyên hợp lệ.")

def calculate_ticket_price(quantity: int, ticket_class: int) -> float:
    """Tính toán chi tiết giá vé dựa vào hạng đặt chỗ và số lượng mua.

    Args:
        quantity (int): Số lượng vé máy bay khách muốn mua.
        ticket_class (int): Hạng vé khách chọn (1: Economy, 2: Business).

    Returns:
        float: Tổng số tiền cuối cùng bao gồm cả phí dịch vụ sân bay (final_total).
    """
    # Xác định đơn giá theo hạng vé
    class_name = "Economy" if ticket_class == 1 else "Business"
    unit_price = BASE_PRICE if ticket_class == 1 else BASE_PRICE * 1.5

    # Tính toán các thành phần tiền tệ (Biến cục bộ)
    subtotal = quantity * unit_price
    service_fee = subtotal * 0.05
    final_total = subtotal + service_fee

    # In hóa đơn chi tiết
    print("-> Xác nhận đặt chỗ:")
    print(f"   Số lượng: {quantity} | Hạng: {class_name}")
    print(f"   Tạm tính: ${subtotal:.1f}")
    print(f"   Phí dịch vụ (5%): ${service_fee:.1f}")
    print(f"   Tổng thanh toán: ${final_total:.1f}")

    return final_total


def process_booking(quantity: int, final_total: float) -> None:
    """Xử lý trừ số lượng ghế và cộng doanh thu toàn cục sau khi kiểm tra ghế trống.

    Args:
        quantity (int): Số lượng ghế khách muốn đặt.
        final_total (float): Tổng số tiền khách cần thanh toán cho đơn hàng.
    """
    global available_seats, flight_revenue

    # Bẫy 1: Chống Overbooking (bán vượt tải)
    if quantity > available_seats:
        print(f"Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống.")
        return

    # Cập nhật trạng thái toàn cục
    available_seats -= quantity
    flight_revenue += final_total
    print(f"Đặt vé thành công! Ghế trống còn lại: {available_seats}")


def process_refund(refund_quantity: int) -> None:
    """Xử lý hoàn vé cho khách, cộng lại ghế trống và hoàn 80% tiền vé cơ bản.

    Args:
        refund_quantity (int): Số lượng vé khách hàng yêu cầu hủy.
    """
    global available_seats, flight_revenue

    # Bẫy 2: Chống hủy khống vé (Ghost Refund)
    if available_seats + refund_quantity > MAX_CAPACITY:
        print("Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra.")
        return

    # Tính số tiền hoàn trả: 80% giá vé cơ bản, không hoàn phí dịch vụ
    refund_amount = refund_quantity * (BASE_PRICE * 0.8)

    # Cập nhật trạng thái toàn cục
    available_seats += refund_quantity
    flight_revenue -= refund_amount

    print("Hủy vé thành công.")
    print(f"Hệ thống đã hoàn lại: ${refund_amount:.1f} (80% giá cơ bản).")
    print(f"Ghế trống hiện tại: {available_seats}")


def show_flight_status() -> None:
    """Hiển thị báo cáo tình trạng ghế ngồi và doanh thu hiện tại của chuyến bay VN2026."""
    booked_seats = MAX_CAPACITY - available_seats
    print("--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print(f"Sức capacity tối đa: {MAX_CAPACITY}")
    print(f"Ghế đã đặt: {booked_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue:.1f}")

def main():
    while True:
        print("\n============= SKYBOOKING SYSTEM =============")
        print("Chuyến bay: VN2026 | Khởi hành: Hà Nội")
        print("1. Đặt vé máy bay")
        print("2. Hủy vé & Hoàn tiền")
        print("3. Xem tình trạng chuyến bay")
        print("4. Đóng hệ thống")
        print("=============================================")

        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            print("--- ĐẶT VÉ MÁY BAY ---")
            quantity = get_validated_input("Nhập số lượng vé: ", "quantity")
            ticket_class = get_validated_input("Chọn hạng vé (1: Economy, 2: Business): ", "class")
            
            # Luồng chảy dữ liệu: Giá trị return từ hàm này làm tham số đầu vào cho hàm kia
            final_total = calculate_ticket_price(quantity, ticket_class)
            process_booking(quantity, final_total)

        elif choice == "2":
            print("--- HỦY VÉ & HOÀN TIỀN ---")
            refund_quantity = get_validated_input("Nhập số lượng vé muốn hủy: ", "quantity")
            process_refund(refund_quantity)

        elif choice == "3":
            show_flight_status()

        elif choice == "4":
            print("Hệ thống đóng. Cảm ơn bạn đã sử dụng dịch vụ SkyBooking!")
            break

        else:
            print("Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 4.")

if __name__ == "__main__":
    main()