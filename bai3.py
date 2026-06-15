import re


class MemberCard:
    point_value_vnd = 1000

    def __init__(self, card_id, customer_name):
        self.card_id = card_id
        self.customer_name = customer_name.title()
        self.__points = 0
        self.__tier = "Standard"

    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier

    @staticmethod
    def is_valid_card_id(card_id):
        return bool(re.fullmatch(r"RC\d{2}", card_id))

    def earn_points(self, bill_amount):
        earned_points = bill_amount // 10000
        self.__points += earned_points

        upgraded = False
        if self.__points >= 100 and self.__tier != "VIP":
            self.__tier = "VIP"
            upgraded = True

        return earned_points, upgraded

    def redeem_points(self, points_to_use):
        if points_to_use <= 0 or points_to_use > self.__points:
            return False, 0

        self.__points -= points_to_use
        discount = points_to_use * MemberCard.point_value_vnd
        return True, discount

    @classmethod
    def update_point_value(cls, new_value):
        cls.point_value_vnd = new_value


cards = [
    MemberCard("RC01", "Nguyen Van A"),
    MemberCard("RC02", "Tran Thi B")
]

cards[0].earn_points(1500000)
cards[1].earn_points(200000)


def find_card(card_id):
    for card in cards:
        if card.card_id == card_id:
            return card
    return None


while True:
    print("\n===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====")
    print("1. Xem danh sách thẻ thành viên")
    print("2. Đăng ký thẻ mới")
    print("3. Khách mua hàng (Tích điểm)")
    print("4. Khách dùng điểm (Đổi ưu đãi)")
    print("5. Cập nhật tỷ giá quy đổi điểm (Hệ thống)")
    print("6. Thoát chương trình")
    print("======================================================")

    choice = input("Chọn chức năng (1-6): ")

    if choice == "1":
        print("\n--- DANH SÁCH THẺ THÀNH VIÊN ---")

        if not cards:
            print("Danh sách thẻ trống!")
        else:
            for index, card in enumerate(cards, start=1):
                print(
                    f"{index}. Mã: {card.card_id} | "
                    f"Tên: {card.customer_name} | "
                    f"Điểm: {card.points} | "
                    f"Hạng: {card.tier}"
                )

    elif choice == "2":
        print("\n--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")

        card_id = input("Nhập mã thẻ: ").strip()

        if not MemberCard.is_valid_card_id(card_id):
            print("\nMã thẻ không đúng định dạng!")
            continue

        if find_card(card_id):
            print("\nMã thẻ đã tồn tại trong hệ thống!")
            print("Vui lòng kiểm tra lại.")
            continue

        customer_name = input("Nhập tên khách hàng: ")

        new_card = MemberCard(card_id, customer_name)
        cards.append(new_card)

        print("\nĐăng ký thẻ thành viên thành công!")
        print(f"Mã thẻ: {new_card.card_id}")
        print(f"Tên khách hàng: {new_card.customer_name}")
        print(f"Điểm ban đầu: {new_card.points}")
        print(f"Hạng thẻ: {new_card.tier}")

    elif choice == "3":
        print("\n--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")

        card_id = input("Nhập mã thẻ: ").strip()
        card = find_card(card_id)

        if not card:
            print("Không tìm thấy thẻ!")
            continue

        bill_amount = int(input("Nhập tổng tiền hóa đơn: "))

        earned_points, upgraded = card.earn_points(bill_amount)

        print(f"\nKhách hàng: {card.customer_name}")
        print(f"Hóa đơn: {bill_amount:,} VNĐ")
        print(f"Số điểm được tích: {earned_points}")
        print(f"Tổng điểm hiện tại: {card.points}")

        if upgraded:
            print("\nChúc mừng! Khách hàng đã được nâng hạng lên VIP.")

        print(f"Hạng thẻ hiện tại: {card.tier}")

    elif choice == "4":
        print("\n--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")

        card_id = input("Nhập mã thẻ: ").strip()
        card = find_card(card_id)

        if not card:
            print("Không tìm thấy thẻ!")
            continue

        points_to_use = int(input("Nhập số điểm muốn sử dụng: "))

        success, discount = card.redeem_points(points_to_use)

        if success:
            print(f"\nĐã trừ {points_to_use} điểm.")
            print(
                f"Khách hàng được giảm giá "
                f"{discount:,} VNĐ vào hóa đơn!"
            )
            print(f"Số điểm còn lại: {card.points}")
            print(f"Hạng thẻ hiện tại: {card.tier}")
        else:
            print("\nKhông thể đổi điểm!")
            print("Số điểm muốn sử dụng vượt quá số điểm hiện có.")
            print(f"Điểm hiện tại của khách: {card.points}")
            print("Điểm cũ được giữ nguyên.")
            print(f"Số điểm sau giao dịch: {card.points}")

    elif choice == "5":
        print("\n--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")

        print(
            f"Tỷ giá hiện tại: "
            f"1 điểm = {MemberCard.point_value_vnd:,} VNĐ"
        )

        new_value = int(input("Nhập tỷ giá mới cho 1 điểm: "))

        MemberCard.update_point_value(new_value)

        print("\nCập nhật tỷ giá thành công!")
        print(
            f"Tỷ giá mới: "
            f"1 điểm = {MemberCard.point_value_vnd:,} VNĐ"
        )

    elif choice == "6":
        print("\nCảm ơn bạn đã sử dụng hệ thống thẻ thành viên Rikkei Coffee!")
        break

    else:
        print("Lựa chọn không hợp lệ!")


"""
1. Thiếu Encapsulation:
Điểm và hạng thẻ là dữ liệu quan trọng nhưng được khai báo public
Điều này cho phép người dùng tự ý sửa điểm từ bên ngoài, làm mất tính toàn vẹn dữ liệu
Khắc phục bằng thuộc tính private (__points, __tier) và chỉ cung cấp getter để đọc dữ liệu

2. Thiếu Data Validation
Mã thẻ có thể nhập sai định dạng như rc01, RCA1, RC100
Khắc phục bằng Static Method is_valid_card_id() để kiểm tra trước khi tạo đối tượng

3. Thiết kế sai nghiệp vụ tích điểm
Điểm chỉ được phép thay đổi thông qua các phương thức nghiệp vụ
Khắc phục bằng Instance Method earn_points() và redeem_points()
Không xây dựng setter cho thuộc tính points

4. Thiết kế sai dữ liệu dùng chung
Tỷ giá quy đổi điểm là dữ liệu dùng chung cho toàn bộ hệ thống.
Khắc phục bằng thuộc tính lớp point_value_vnd và Class Method update_point_value()

5. Thiếu kiểm tra giao dịch
Khách hàng có thể đổi số điểm lớn hơn số điểm hiện có dẫn đến dữ liệu âm
Khắc phục bằng kiểm tra điều kiện trong redeem_points() và từ chối giao dịch không hợp lệ

"""