from abc import ABC, abstractmethod


class BaseAccount(ABC):
    bank_name = "Vietcombank"

    def __init__(self, account_number, owner_name):
        self.account_number = account_number
        self.owner_name = owner_name
        self.__balance = 0

    @property
    def owner_name(self):
        return self.__owner_name

    @owner_name.setter
    def owner_name(self, value):
        self.__owner_name = " ".join((value.strip()).split()).upper()

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, new_balance):
        self.__balance = new_balance

    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    def __add__(self, other):
        return self.balance + other.balance

    def __lt__(self, other):
        return self.balance < other.balance

    @staticmethod
    def validate_account_number(account_number):
        if not account_number.isdigit():
            return False
        elif len(account_number) != 10:
            return False

        return True

    @classmethod
    def update_bank_name(cls, new_name):
        cls.bank_name = new_name


class SavingsAccount(BaseAccount):
    def __init__(self, account_number, owner_name, interest_rate):
        super().__init__(account_number, owner_name)
        self.interest_rate = interest_rate

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("Số dư còn lại trong tài khoản k đủ!!")
            return False
        penalty = amount * 0.02
        self.balance -= penalty + amount

    def apply_interest(self):
        a = self.balance * self.interest_rate
        self.balance += self.balance * self.interest_rate
        return a


class CreditAccount(BaseAccount):
    def __init__(self, account_number, owner_name, credit_limit):
        super().__init__(account_number, owner_name)
        self.credit_limit = credit_limit

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):

        if self.balance - amount < -self.credit_limit:
            print("Vượt quá hạn mức chi tiêu ")
            return
        self.balance -= amount


class DigitalPremiumMixin:
    def cashback_reward(self, amount):
        if amount >= 5_000_000:
            self.balance += amount * 0.01


class HybridAccount(SavingsAccount, DigitalPremiumMixin):
    def __init__(self, account_number, owner_name, interest_rate):
        super().__init__(account_number, owner_name, interest_rate)

class VNPayGateway:

    def execute_pay(self, account, amount):

        print(
            f"[Hệ thống VNPay]: Đang kết nối tới tài khoản {account.account_number}..."
        )

        account.withdraw(amount)
        
class ViettelMoneyGateway:

    def execute_pay(self, account, amount):

        print(
            f"[Hệ thống Viettel Money]: Đang kết nối tới tài khoản {account.account_number}..."
        )

        account.withdraw(amount)

def process_payment(payment_gateway, account, amount):

    payment_gateway.execute_pay(account, amount)

    print("Xác thực thanh toán bằng Duck Typing thành công!")

    print(
        f"Tài khoản đã thanh toán hóa đơn giá trị: {amount:,.0f} VND."
    )

    print(
        f"Số dư mới: {account.balance:,.0f} VND."
    )
accounts = []
current_account = None


# Chức năng 1: Mở tài khoản mới
def opend_account():
    global current_account
    while True:
        choice = input("""\n--- CHỌN LOẠI TÀI KHOẢN ---
1. Savings Account (Tài khoản Tiết kiệm)
2. Credit Account (Tài khoản Tín dụng)
3. Hybrid Account (Tài khoản Đa năng)
4. Thoát
Chọn loại tài khoản (1-3):  """)
        match choice:
            case "1":
                acc_number = input("Nhập số tài khoản 10 chữ số: ")
                if not BaseAccount.validate_account_number(acc_number):
                    print("Phải nhập 10 chữ số !")
                    return

                acc_name = input("Nhập tên chủ tài khoản: ")

                interest_rate = float(input("Nhập lãi suất năm (ví dụ 0.05): "))

                acc_new = SavingsAccount(acc_number, acc_name, interest_rate)

                accounts.append(acc_new)
                current_account = acc_new

                print("Mở tài khoản Tiết kiệm thành công")
                print(f"Chủ tài khoản là : {acc_new.owner_name}")
                return

            case "2":
                acc_number = input("Nhập số tài khoản 10 chữ số: ")
                if not BaseAccount.validate_account_number(acc_number):
                    print("Phải nhập 10 chữ số !")
                    return

                acc_name = input("Nhập tên chủ tài khoản: ")

                interest_rate = int(input("Nhập hạn mức chi tiêu : "))

                acc_new = CreditAccount(acc_number, acc_name, interest_rate)

                current_account = acc_new
                accounts.append(acc_new)

                print("Mở tài khoản Tín dụng thành công")
                print(f"Chủ tài khoản là : {acc_new.owner_name}")
                return
            case "3":
                acc_number = input("Nhập số tài khoản 10 chữ số: ")
                if not BaseAccount.validate_account_number(acc_number):
                    print("Phải nhập 10 chữ số !")
                    return

                acc_name = input("Nhập tên chủ tài khoản: ")

                interest_rate = float(input("Nhập lãi suất năm (ví dụ 0.05): "))

                acc_new = HybridAccount(acc_number, acc_name, interest_rate)

                current_account = acc_new
                accounts.append(acc_new)

                print("Mở tài khoản Đa năng thành công")
                print(f"Chủ tài khoản là : {acc_new.owner_name}")
                return
            case "4":
                print("Thoát")
                break
            case _:
                print("Vui lòng chọn từ 1 đến 3")
                continue


# *** Chức năng 2: Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)
def view_acc():
    if not accounts:
        print(
            "Hệ thống chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước."
        )
        return

    print(f"""\n--- THÔNG TIN TÀI KHOẢN HIỆN TẠI ---
Loại tài khoản: {type(current_account).__name__}
Ngân hàng: {BaseAccount.bank_name}
Số tài khoản: {current_account.account_number}
Chủ tài khoản: {current_account.owner_name}
Số dư: {current_account.balance:,} VND""")
    if isinstance(current_account, SavingsAccount):
        print(f"Lãi suất: {current_account.interest_rate * 100}% / năm")
    else:
        print(f"Hạn mức tín dụng còn lại : {current_account.credit_limit:,}")

    print(f"\nMRO: ")

    for cls in type(current_account).mro():
        print(cls.__name__ + " - ", end="")


# *** Chức năng 3: Giao dịch Nạp / Rút tiền & Tính điểm thưởng (Đa hình)
def transaction():

    global current_account

    if not accounts:
        print(
            "Hệ thống chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước."
        )
        return

    while True:
        choice = input("""\n--- GIAO DỊCH NẠP / RÚT TIỀN ---
  1. Nạp tiền
  2. Rút tiền
Chọn giao dịch (1-2): """)
        match choice:
            case "1":
                amount = int(input("Nhập số tiền nạp: "))

                current_account.deposit(amount)

                print("Nạp tiền thành công!")

                if isinstance(current_account, HybridAccount):
                    old_balance = current_account.balance

                    current_account.cashback_reward(amount)

                    cashback = current_account.balance - old_balance

                    if cashback > 0:
                        print(
                            f"[Ưu đãi Premium]: Bạn được hoàn tiền 1% ({cashback:,.0f} VND) vào tài khoản!"
                        )

                print(f"Số dư mới: {current_account.balance:,.0f} VND")
                return

            case "2":
                amount = int(input("Nhập số tiền cần rút: "))
                if isinstance(current_account, SavingsAccount):
                    old_balance = current_account.balance

                    result = current_account.withdraw(amount)

                    if result is False:
                        return

                    penalty = amount * 0.02

                    print("Rút tiền thành công!")
                    print(f"Số tiền rút: {amount:,.0f} VND")
                    print(f"Phí phạt rút trước hạn (2%): {penalty:,.0f} VND")
                    print(f"Số dư còn lại: {current_account.balance:,.0f} VND")
                    return
                elif isinstance(current_account, CreditAccount):
                    old_balance = current_account.balance

                    current_account.withdraw(amount)

                    if old_balance == current_account.balance:
                        return

                    print("Rút tiền thành công! (Sử dụng hạn mức thấu chi)")
                    print(f"Số tiền rút: {amount:,.0f} VND")
                    print(f"Số dư hiện tại: {current_account.balance:,.0f} VND")
                    return

            case _:
                print("Vui lòng chọn chức năng 1 hoặc 2")
                continue


# *** Chức năng 4: Tích lũy / Áp dụng lãi suất định kỳ
def apply_interest_menu():

    if current_account is None:
        print("Vui lòng mở tài khoản trước!")
        return

    print("\n--- TÍNH LÃI ĐỊNH KỲ ---")

    if isinstance(current_account, CreditAccount):
        print("Tài khoản tín dụng không hỗ trợ tích lũy lãi suất!")
        return

    old_balance = current_account.balance

    interest = current_account.apply_interest()

    print(f"Số dư trước tính lãi: {old_balance:,.0f} VND")

    print(f"Lãi suất năm: {current_account.interest_rate * 100:.1f}%")

    print(f"Tiền lãi nhận được: +{interest:,} VND")

    print(f"Số dư mới sau khi cộng lãi: {current_account.balance:,} VND")


# *** Chức năng 5: Kiểm tra tính năng gộp tài khoản & So sánh (Overloading)
def compare_accounts():

    if current_account is None:
        print("Vui lòng mở tài khoản trước!")
        return

    if len(accounts) < 2:
        print("Cần ít nhất 2 tài khoản để thực hiện chức năng này!")
        return

    print("\n--- ĐỒNG BỘ & SO SÁNH TÀI KHOẢN (OPERATOR OVERLOADING) ---")

    print(
        f"Tài khoản hiện tại (A): {current_account.owner_name} "
        f"(Số dư: {current_account.balance:,.0f} VND)"
    )

    print("\nDanh sách tài khoản đối ứng:")

    available_accounts = []

    index = 1

    for acc in accounts:

        if acc is not current_account:

            available_accounts.append(acc)

            print(
                f"{index}. "
                f"{acc.account_number} "
                f"({acc.owner_name} - "
                f"Số dư: {acc.balance:,.0f} VND)"
            )

            index += 1

    try:
        choice = int(input("\nChọn tài khoản đối ứng (B): "))

        other_account = available_accounts[choice - 1]

    except (ValueError, IndexError):
        print("Lựa chọn không hợp lệ!")
        return

    print("\n===== KẾT QUẢ =====")

    # __lt__
    if current_account < other_account:

        print(
            "[Kết quả So sánh (__lt__)]: "
            "Số dư tài khoản A NHỎ HƠN số dư tài khoản B."
        )

    elif other_account < current_account:

        print(
            "[Kết quả So sánh (__lt__)]: "
            "Số dư tài khoản A LỚN HƠN số dư tài khoản B."
        )

    else:

        print("[Kết quả So sánh (__lt__)]: " "Hai tài khoản có số dư bằng nhau.")

    # __add__
    total_money = current_account + other_account

    print(
        f"[Kết quả Tổng hợp (__add__)]: "
        f"Tổng số tiền sở hữu của cả 2 tài khoản là: "
        f"{total_money:,.0f} VND."
    )


# *** Chức năng 6: Thanh toán hóa đơn qua Cổng trung gian (Duck Typing)
def payment_menu():

    global current_account

    if current_account is None:
        print("Vui lòng mở tài khoản trước!")
        return

    while True:

        choice = input(
            """\n--- THANH TOÁN HÓA ĐƠN QUA CỔNG TRUNG GIAN ---
1. Thanh toán qua VNPay
2. Thanh toán qua Viettel Money
Chọn cổng thanh toán (1-2): """
        )

        match choice:

            case "1":

                gateway = VNPayGateway()

            case "2":

                gateway = ViettelMoneyGateway()

            case _:

                print("Vui lòng chọn 1 hoặc 2")
                continue

        amount = int(
            input("Nhập số tiền hóa đơn: ")
        )

        old_balance = current_account.balance

        process_payment(
            gateway,
            current_account,
            amount
        )

        if old_balance == current_account.balance:
            return

        return


def main():
    while True:
        choice = input("""\n===== VIETCOMBANK DIGIBANK PRO SIMULATOR =====
  1. Mở tài khoản mới (Chọn loại tài khoản)
  2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)
  3. Giao dịch Nạp / Rút tiền & Tính điểm thưởng (Đa hình)
  4. Tích lũy / Áp dụng lãi suất định kỳ
  5. Kiểm tra tính năng gộp tài khoản & So sánh (Overloading)
  6. Thanh toán hóa đơn qua Cổng trung gian (Duck Typing)
  7. Thoát chương trình
==============================================
Chọn chức năng (1-7): """)
        match choice:
            case "1":
                opend_account()
            case "2":
                view_acc()
            case "3":
                transaction()
            case "4":
                apply_interest_menu()
            case "5":
                compare_accounts()
            case "6":
              payment_menu()
            case "7":
                print("Thoát")
                break
            case _:
                print("Vui lòng chọn từ 1 đến 7")
                continue


if __name__ == "__main__":
    main()
