"""
PHÂN TÍCH THIẾT KẾ

1. point_value_vnd nên là Class Attribute vì đây là tỷ giá dùng chung cho toàn bộ thẻ thành viên.
Nếu khai báo trong __init__ (self.point_value_vnd), mỗi thẻ sẽ có một tỷ giá riêng.
Khi cập nhật tỷ giá ở chức năng 5, hệ thống phải sửa từng đối tượng một, dễ gây sai lệch dữ liệu.

2. is_valid_card_id nên dùng @staticmethod vì hàm chỉ kiểm tra định dạng chuỗi card_id,
không sử dụng dữ liệu của object (self) hoặc class (cls).
Không cần tạo object trước khi kiểm tra.
Có thể gọi trực tiếp:
MemberCard.is_valid_card_id("RC01")

3. Name Mangling (__points) giúp bảo vệ dữ liệu điểm tích lũy.
Người dùng không thể trực tiếp sửa:
card.__points = 1000
để gian lận điểm thưởng.
Điểm chỉ được thay đổi thông qua các phương thức nghiệp vụ:
earn_points() và redeem_points().
"""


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
        if len(card_id) != 4:
            return False

        if not card_id.startswith("RC"):
            return False

        return card_id[2:].isdigit()

    def earn_points(self, bill_amount):
        earned = bill_amount // 10000
        self.__points += earned

        upgraded = False

        if self.__points >= 100 and self.__tier != "VIP":
            self.__tier = "VIP"
            upgraded = True

        return earned, upgraded

    def redeem_points(self, points_to_use):
        if points_to_use <= 0:
            return False, 0

        if points_to_use > self.__points:
            return False, 0

        self.__points -= points_to_use

        discount = points_to_use * MemberCard.point_value_vnd

        return True, discount

    @classmethod
    def update_point_value(cls, new_value):
        if new_value > 0:
            cls.point_value_vnd = new_value


cards_database = [
    MemberCard("RC01", "Nguyen Van A"),
    MemberCard("RC02", "Tran Thi B")
]

cards_database[0].earn_points(1500000)  # 150 điểm => VIP
cards_database[1].earn_points(200000)   # 20 điểm


def find_card(card_id):
    for card in cards_database:
        if card.card_id == card_id:
            return card
    return None

def show_list():
    print("\n--- DANH SÁCH THẺ THÀNH VIÊN ---")

    if not cards_database:
        print("Chưa có dữ liệu.")
        return

    for index, card in enumerate(cards_database, start=1):
        print(
            f"{index}. Mã: {card.card_id} | "
            f"Tên: {card.customer_name:<20} | "
            f"Điểm: {card.points:<3} | "
            f"Hạng: {card.tier}"
        )

def add_member():
    print("\n--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")

    card_id = input("Nhập mã thẻ: ").strip()

    if not MemberCard.is_valid_card_id(card_id):
        print("Mã thẻ không đúng định dạng!")
        return

    if find_card(card_id):
        print("\nMã thẻ đã tồn tại trong hệ thống!")
        print("Vui lòng kiểm tra lại.")
        return

    customer_name = input("Nhập tên khách hàng: ")

    new_card = MemberCard(card_id, customer_name)
    cards_database.append(new_card)

    print("\nĐăng ký thẻ thành viên thành công!")
    print(f"Mã thẻ: {new_card.card_id}")
    print(f"Tên khách hàng: {new_card.customer_name}")
    print(f"Điểm ban đầu: {new_card.points}")
    print(f"Hạng thẻ: {new_card.tier}")

def buying():
    print("\n--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")

    card_id = input("Nhập mã thẻ: ").strip()

    card = find_card(card_id)

    if not card:
        print("Không tìm thấy thẻ thành viên!")
        return

    try:
        bill_amount = int(input("Nhập tổng tiền hóa đơn: "))

        if bill_amount <= 0:
            print("Hóa đơn phải lớn hơn 0!")
            return

    except ValueError:
        print("Dữ liệu không hợp lệ!")
        return

    earned, upgraded = card.earn_points(bill_amount)

    print(f"\nKhách hàng: {card.customer_name}")
    print(f"Hóa đơn: {bill_amount:,} VNĐ")
    print(f"Số điểm được tích: {earned}")
    print(f"Tổng điểm hiện tại: {card.points}")

    if upgraded:
        print("\nChúc mừng! Khách hàng đã được nâng hạng lên VIP.")

    print(f"Hạng thẻ hiện tại: {card.tier}")

def use_point():
    print("\n--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")

    card_id = input("Nhập mã thẻ: ").strip()

    card = find_card(card_id)

    if not card:
        print("Không tìm thấy thẻ thành viên!")
        return

    try:
        points_to_use = int(input("Nhập số điểm muốn sử dụng: "))
    except ValueError:
        print("Dữ liệu không hợp lệ!")
        return

    old_points = card.points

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
        print(f"Điểm hiện tại của khách: {old_points}")
        print("Điểm cũ được giữ nguyên:")
        print(f"Số điểm sau giao dịch: {card.points}")

def update_point_exchange():
    print("\n--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")

    print(
        f"Tỷ giá hiện tại: "
        f"1 điểm = {MemberCard.point_value_vnd:,} VNĐ"
    )

    try:
        new_value = int(
            input("Nhập tỷ giá mới cho 1 điểm: ")
        )

        if new_value <= 0:
            print("Tỷ giá phải lớn hơn 0!")
            return

    except ValueError:
        print("Dữ liệu không hợp lệ!")
        return

    MemberCard.update_point_value(new_value)

    print("\nCập nhật tỷ giá thành công!")
    print(
        f"Tỷ giá mới: "
        f"1 điểm = {MemberCard.point_value_vnd:,} VNĐ"
    )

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
    match choice:
        case "1":
            show_list()
        case "2":
            add_member()

        case "3":
            buying()
        case "4":
            use_point()
        case "5":
            update_point_exchange()
        case "6":
            print("Cảm ơn bạn đã sử dụng hệ thống thẻ thành viên Rikkei Coffee!")
            break
        case _:
            print("[Lỗi] Vui lòng chọn đúng chức năng (1-6)!")

