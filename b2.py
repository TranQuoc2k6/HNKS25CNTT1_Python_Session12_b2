saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:
    print("""
===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====
1. Xem danh sách sổ tiết kiệm
2. Mở sổ tiết kiệm mới
3. Cập nhật thông tin sổ tiết kiệm
4. Tất toán hoặc xóa sổ tiết kiệm
5. Tính lãi dự kiến khi đến hạn
6. Kiểm tra điều kiện rút trước hạn
7. Thoát chương trình
""")
    choice = input("Nhập lựa chọn của bạn: ")
    print()
    match choice:
        case "1":
            print("Danh sách sổ tiết kiệm:")
            for idex, value in enumerate(saving_accounts):
                print(f"{idex + 1}. Mã sổ: {value["account_id"]} | Khách hàng: {value["customer_name"]} | Số tiền gửi: {value["balance"]} | Kỳ hạn: {value["term_months"]} tháng | Lãi suất: {value["interest_rate"]}%/năm | Trạng thái: {value["status"]}") 

        case "2":
            flag = 0
            input_account_id = input(" - Nhập mã sổ tiết kiệm: ").strip().upper()
            for elm in saving_accounts:
                if input_account_id == elm["account_id"]:
                    flag = 1
                    break
            if flag == 0:
                input_customer_name = input(" - Nhập tên khách hàng: ").strip().title()
                while input_customer_name == "":
                    print("Tên khách hàng không được để trống")
                    input_customer_name = input(" - Nhập tên khách hàng: ").strip().title()

                input_balance = int(input(" - Nhập số tiền gửi: "))
                while input_balance <= 0:
                    print("Số lượng không hợp lệ")
                    input_balance = int(input(" - Nhập số tiền gửi: "))

                input_update_term_months = int(input(" - Nhập kỳ hạn gửi theo tháng: "))
                while input_update_term_months <= 0:
                    print("Kỳ hạn không hợp lệ")
                    input_update_term_months = int(input(" - Nhập kỳ hạn gửi theo tháng: "))

                input_interest_rate = float(input(" - Nhập lãi suất năm: "))
                while input_interest_rate <= 0:
                    print("Lãi suất năm không hợp lệ")
                    input_interest_rate = float(input(" - Nhập lãi suất năm: "))
                
                child_elm = {
                    "account_id": input_account_id,
                    "customer_name": input_customer_name,
                    "balance": input_balance,
                    "term_months": input_update_term_months,
                    "interest_rate": input_interest_rate,
                    "status": "active"
                }

                saving_accounts.append(child_elm)
                print("Mở sổ tiết kiệm thành công")
            else:
                print("Mã sổ tiết kiệm đã tồn tại!")
        case "3":
            flag = 0
            input_update_account_id = input(" - Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()
            for elm in saving_accounts:
                if input_update_account_id == elm["account_id"]:
                    flag = 1
                    if elm["status"] == "active":
                        input_update_customer_name = input(" - Nhập tên khách hàng mới: ").strip().title()
                        while input_update_customer_name == "":
                            print("Tên khách hàng mới không được để trống")

                        input_update_balance = int(input(" - Nhập số tiền gửi mới: "))
                        while input_update_balance <= 0:
                            print("Tiền gửi không hợp lệ")
                            input_update_balance = int(input(" - Nhập số tiền gửi mới: "))

                        input_update_term_months = int(input(" - Nhập kỳ hạn mới theo tháng: "))
                        while input_update_term_months <= 0:
                            print("Kỳ hạn mới theo tháng không hợp lệ")
                            input_update_term_months = int(input(" - Nhập kỳ hạn mới theo tháng: "))

                        input_update_interest_rate = float(input(" - Nhập lãi suất năm mới: "))
                        while input_update_interest_rate <= 0:
                            print("Lãi suất năm mới không hợp lệ")
                            input_update_interest_rate = float(input(" - Nhập lãi suất năm mới: "))

                        elm["customer_name"] = input_update_customer_name
                        elm["balance"] = input_update_balance
                        elm["term_months"] = input_update_term_months
                        elm["interest_rate"] = input_update_interest_rate

                        print("Cập nhật thành công!")
                    else:
                        print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
            if flag == 0:
                print("Không tìm thấy mã sổ tiết kiệm!")
        case "4":
            flag = 0
            input_final_settlement_id = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").strip().upper()
            for elm in saving_accounts:
                if input_final_settlement_id == elm["account_id"]:
                    flag = 1
                    elm["status"] = "closed"
                    print("Tất toán thành công!")
            if flag == 0:
                print("Mã sổ tiết kiệm không tồn tại")
        case "5":
            flag = 0
            input_expected_profit_id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()
            for elm in saving_accounts:
                if input_expected_profit_id == elm["account_id"]:
                    flag = 1
                    if elm["status"] == "active":
                        expected_profit = elm["balance"] * elm["interest_rate"] / 100 * elm["term_months"] / 12
                        total_money = elm["balance"] + expected_profit
                        print(f"Tiền lãi dự kiến: {expected_profit}")
                        print(f"Tổng tiền nhận khi đến hạn: {total_money}")
                    else:
                        print("Không thể thao tác với sổ tiết kiệm đã tất toán")
            if flag == 0:
                print("Mã sổ tiết kiệm không tồn tại!")

        case "6":
            flag = 0
            input_check_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()
            for elm in saving_accounts:
                if input_check_id == elm["account_id"]:
                    flag = 1
                    if elm["status"] == "active":
                        input_actual_month = int(input("Nhập số tháng thực gửi: "))
                        while input_actual_month <= 0:
                            print("Số tháng gửi không hợp lệ!")
                            input_actual_month = int(input("Nhập số tháng thực gửi: "))

                        if input_actual_month < elm["term_months"]:
                            real_interest = elm["balance"] * 0.5 / 100 * input_actual_month / 12
                            total_real_money = elm["balance"] + real_interest
                            print("Rút trước hạn với lãi suất 0.5%")
                            print(f"Tiền lãi thực nhận: {real_interest}")
                            print(f"Tổng tiền thực nhận: {total_real_money}")
                        else:
                            real_interest = elm["balance"] * elm["interest_rate"] / 100 * input_actual_month / 12
                            total_real_money = elm["balance"] + real_interest
                            print("Khách hàng đủ điều kiện hưởng lãi đúng hạn.")
                            print(f"Tiền lãi thực nhận: {real_interest}")
                            print(f"Tổng tiền thực nhận: {total_real_money}")
                    else:
                        print("Không thể thao tác với sổ tiết kiệm đã tất toán")
            if flag == 0:
                print("Mã sổ tiết kiệm không tồn tại!")
        case "7":
            print("Đã thoát chương trình!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng chọn lại!")

