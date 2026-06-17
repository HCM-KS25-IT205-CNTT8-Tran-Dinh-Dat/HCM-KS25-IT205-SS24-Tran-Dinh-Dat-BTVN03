import re


class MemberCard:
    # Class Attribute
    point_value_vnd = 1000

    def __init__(self, card_id, name):
        self.card_id = card_id
        self.name = name.title()
        self.__points = 0
        self.__tier = "Standard"

    # Getter
    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier

    # Instance Method - Tích điểm
    def earn_points(self, bill_amount):
        earned = bill_amount // 10000
        self.__points += earned

        upgraded = False
        if self.__points >= 100 and self.__tier != "VIP":
            self.__tier = "VIP"
            upgraded = True

        return earned, upgraded

    # Instance Method - Đổi điểm
    def redeem_points(self, points_to_use):
        if points_to_use <= 0:
            print("Số điểm sử dụng phải lớn hơn 0!")
            return False

        if points_to_use > self.__points:
            print("Không thể đổi điểm!")
            print("Số điểm muốn sử dụng vượt quá số điểm hiện có.")
            print(f"Điểm hiện tại của khách: {self.__points}")
            print("Điểm cũ được giữ nguyên.")
            print(f"Số điểm sau giao dịch: {self.__points}")
            return False

        self.__points -= points_to_use
        discount = points_to_use * MemberCard.point_value_vnd

        print(f"Đã trừ {points_to_use} điểm.")
        print(f"Khách hàng được giảm giá {discount:,} VNĐ vào hóa đơn!")
        print(f"Số điểm còn lại: {self.__points}")
        print(f"Hạng thẻ hiện tại: {self.__tier}")

        return True

    # Class Method
    @classmethod
    def update_point_value(cls, new_value):
        if new_value > 0:
            cls.point_value_vnd = new_value
            return True
        return False

    # Static Method
    @staticmethod
    def is_valid_card_id(card_id):
        return bool(re.fullmatch(r"RC\d{2}", card_id))


# ======================
# DATABASE
# ======================

cards_database = [
    MemberCard("RC01", "Nguyen Van A"),
    MemberCard("RC02", "Tran Thi B")
]

# Dữ liệu mẫu
cards_database[0]._MemberCard__points = 150
cards_database[0]._MemberCard__tier = "VIP"

cards_database[1]._MemberCard__points = 20


# ======================
# HÀM TÌM THẺ
# ======================

def find_card(card_id):
    for card in cards_database:
        if card.card_id == card_id:
            return card
    return None


# ======================
# MENU
# ======================

while True:
    print("\n===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====")
    print("1. Xem danh sách thẻ thành viên")
    print("2. Đăng ký thẻ mới")
    print("3. Khách mua hàng (Tích điểm)")
    print("4. Khách dùng điểm (Đổi ưu đãi)")
    print("5. Cập nhật tỷ giá quy đổi điểm")
    print("6. Thoát chương trình")
    print("================================================")

    choice = input("Chọn chức năng (1-6): ")

    # Chức năng 1
    if choice == "1":
        print("\n--- DANH SÁCH THẺ THÀNH VIÊN ---")

        if not cards_database:
            print("Chưa có thẻ thành viên nào.")
        else:
            for index, card in enumerate(cards_database, start=1):
                print(
                    f"{index}. Mã: {card.card_id} | "
                    f"Tên: {card.name} | "
                    f"Điểm: {card.points} | "
                    f"Hạng: {card.tier}"
                )

    # Chức năng 2
    elif choice == "2":
        print("\n--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")

        card_id = input("Nhập mã thẻ: ").strip().upper()

        if find_card(card_id):
            print("\nMã thẻ đã tồn tại trong hệ thống!")
            print("Vui lòng kiểm tra lại.")
            continue

        if not MemberCard.is_valid_card_id(card_id):
            print("Mã thẻ không hợp lệ!")
            print("Ví dụ hợp lệ: RC01, RC99")
            continue

        name = input("Nhập tên khách hàng: ").strip()

        new_card = MemberCard(card_id, name)
        cards_database.append(new_card)

        print("\nĐăng ký thẻ thành viên thành công!")
        print(f"Mã thẻ: {new_card.card_id}")
        print(f"Tên khách hàng: {new_card.name}")
        print(f"Điểm ban đầu: {new_card.points}")
        print(f"Hạng thẻ: {new_card.tier}")

    # Chức năng 3
    elif choice == "3":
        print("\n--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")

        card_id = input("Nhập mã thẻ: ").strip().upper()
        card = find_card(card_id)

        if not card:
            print("Không tìm thấy thẻ!")
            continue

        try:
            bill_amount = int(input("Nhập tổng tiền hóa đơn: "))

            if bill_amount <= 0:
                print("Hóa đơn phải lớn hơn 0!")
                continue

            earned, upgraded = card.earn_points(bill_amount)

            print(f"\nKhách hàng: {card.name}")
            print(f"Hóa đơn: {bill_amount:,} VNĐ")
            print(f"Số điểm được tích: {earned}")
            print(f"Tổng điểm hiện tại: {card.points}")

            if upgraded:
                print("\nChúc mừng! Khách hàng đã được nâng hạng lên VIP.")

            print(f"Hạng thẻ hiện tại: {card.tier}")

        except ValueError:
            print("Vui lòng nhập số hợp lệ!")

    # Chức năng 4
    elif choice == "4":
        print("\n--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")

        card_id = input("Nhập mã thẻ: ").strip().upper()
        card = find_card(card_id)

        if not card:
            print("Không tìm thấy thẻ!")
            continue

        try:
            points_to_use = int(input("Nhập số điểm muốn sử dụng: "))
            card.redeem_points(points_to_use)

        except ValueError:
            print("Vui lòng nhập số nguyên!")

    # Chức năng 5
    elif choice == "5":
        print("\n--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")
        print(
            f"Tỷ giá hiện tại: "
            f"1 điểm = {MemberCard.point_value_vnd:,} VNĐ"
        )

        try:
            new_value = int(input("Nhập tỷ giá mới cho 1 điểm: "))

            if MemberCard.update_point_value(new_value):
                print("\nCập nhật tỷ giá thành công!")
                print(
                    f"Tỷ giá mới: "
                    f"1 điểm = {MemberCard.point_value_vnd:,} VNĐ"
                )
            else:
                print("Tỷ giá không hợp lệ!")

        except ValueError:
            print("Vui lòng nhập số nguyên!")

    # Chức năng 6
    elif choice == "6":
        print("Cảm ơn bạn đã sử dụng hệ thống thẻ thành viên Rikkei Coffee!")
        break

    else:
        print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 6.")