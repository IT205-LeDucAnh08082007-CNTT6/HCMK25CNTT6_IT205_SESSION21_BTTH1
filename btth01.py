import logging
from pathlib import Path
curr_file = Path(__file__).resolve()

log_dir = curr_file.parent

log_path = log_dir / "momo_transactions.log"

logging.basicConfig(
    filename = str(log_path),
    filemode = "a",
    level=logging.INFO,
    format = "%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

def display_menu():
    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem số dư hiện tại")
    print("4. Thoát chương trình")
    print("=====================================")


def deposit(current_balance: int, amount: int) -> int:
    if amount <= 0:
        raise ValueError("Số tiền giao dịch phải lớn hơn 0.")
    return current_balance + amount


def transfer(current_balance: int, amount: int) -> int:
    if amount <= 0:
        raise ValueError("Số tiền giao dịch phải lớn hơn 0.")
    if amount > current_balance:
        raise IndexError("Số dư của bạn không đủ.")
    return current_balance - amount


def execute_deposit(current_balance: int) -> int:
    print("\n--- NẠP TIỀN VÀO VÍ ---")
    try:
        amount = int(input("Nhập số tiền cần nạp: "))
        new_balance = deposit(current_balance, amount)
        
        print(f"\nNạp tiền thành công: +{amount:,} VND")
        print(f"Số dư hiện tại: {new_balance:,} VND")
        
        logging.info(
            f"Deposit successful: +{amount} VND. "
            f"Current Balance: {new_balance}"
        )
        return new_balance

    except ValueError as error:
        if "invalid literal" in str(error):
            print("Lỗi: Vui lòng nhập số tiền hợp lệ.")
            logging.error("ValueError: Invalid numeric input for deposit.")
        else:
            print(f"Lỗi: {error}")
            logging.error(f"InvalidAmountError: Attempted to process.")
        return current_balance


def execute_transfer(current_balance: int) -> int:
    print("\n--- CHUYỂN TIỀN ---")
    phone = input("Nhập số điện thoại người nhận: ").strip()
    
    try:
        amount = int(input("Nhập số tiền cần chuyển: "))
        
        if amount >= 10000000:
            logging.warning(
                f"High value transaction detected: {amount} VND to {phone}"
            )
            
        new_balance = transfer(current_balance, amount)
        
        print(f"\nChuyển tiền thành công tới số điện thoại {phone}.")
        print(f"Số tiền đã chuyển: {amount:,} VND")
        print(f"Số dư còn lại: {new_balance:,} VND")
        
        logging.info(
            f"Transfer successful: -{amount} VND to {phone}. "
            f"Current Balance: {new_balance}"
        )
        return new_balance

    except ValueError as error:
        if "invalid literal" in str(error):
            print("Lỗi: Vui lòng nhập số tiền hợp lệ.")
            logging.error("ValueError: Invalid numeric input for transfer.")
        else:
            print(f"Giao dịch thất bại: {error}")
            logging.error(f"InvalidAmountError: Attempted to process.")
        return current_balance
        
    except IndexError as error:
        print(f"Giao dịch thất bại: {error}")
        logging.error(
            f"InsufficientBalanceError: Attempted to transfer {amount} "
            f"VND with balance {current_balance} VND."
        )
        return current_balance


def execute_check_balance(current_balance: int):
    print("\n--- SỐ DƯ VÍ MOMO ---")
    print(f"Số dư hiện tại: {current_balance:,} VND")
    logging.info(f"Balance checked. Current Balance: {current_balance}")


def execute_shutdown():
    print("Cảm ơn bạn đã sử dụng dịch vụ")
    logging.info("System shutdown")


def main():
    balance = 0

    while True:
        display_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        match choice:
            case "1":
                balance = execute_deposit(balance)
            case "2":
                balance = execute_transfer(balance)
            case "3":
                execute_check_balance(balance)
            case "4":
                execute_shutdown()
                break
            case _:
                print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 4.")


main()