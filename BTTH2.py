# (1) Phân tích và thiết kế giải pháp + (2) Viết code

# Input: danh sách saving_accounts gồm nhiều dictionary, mỗi dictionary chứa:
#    "account_id", "customer_name", "balance", "term_months", "interest_rate", "status"
# Output: in ra danh sách sổ tiết kiệm, mở mới, cập nhật, tất toán, tính lãi, kiểm tra rút trước hạn, hoặc thoát chương trình
#
# Giải pháp:
# - Dùng vòng lặp while True để hiển thị menu chính cho đến khi chọn thoát
# - Chức năng 1: hiển thị danh sách sổ tiết kiệm
# - Chức năng 2: mở sổ tiết kiệm mới
# - Chức năng 3: cập nhật thông tin sổ tiết kiệm
# - Chức năng 4: tất toán sổ tiết kiệm
# - Chức năng 5: tính lãi dự kiến khi đến hạn
# - Chức năng 6: kiểm tra điều kiện rút trước hạn
# - Chức năng 7: thoát chương trình
# - Edge case: xử lý mã trùng, tên trống, dữ liệu không hợp lệ, thao tác trên sổ closed, mã không tồn tại, nhập sai menu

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
    print("\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán hoặc xóa sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn (1-7): ")

    match choice:
        case "1":
            if saving_accounts:
                print("Danh sách sổ tiết kiệm:")
                for i, acc in enumerate(saving_accounts, start=1):
                    print(f"{i}. Mã sổ: {acc['account_id']} | Khách hàng: {acc['customer_name']} | Số tiền gửi: {acc['balance']} | Kỳ hạn: {acc['term_months']} tháng | Lãi suất: {acc['interest_rate']}%/năm | Trạng thái: {acc['status']}")
            else:
                print("Danh sách sổ tiết kiệm hiện đang trống")

        case "2":
            new_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
            new_name = input("Nhập tên khách hàng: ").strip()
            if not new_name:
                print("Tên khách hàng không được để trống")
                continue
            
            exists = any(acc["account_id"] == new_id for acc in saving_accounts)
            if exists:
                print("Mã sổ tiết kiệm đã tồn tại!")
                continue

            str_balance = input("Nhập số tiền gửi: ").strip()
            str_term = input("Nhập kỳ hạn gửi theo tháng: ").strip()
            str_rate = input("Nhập lãi suất năm: ").strip()

            # Kiểm tra dữ liệu nhập có phải là số hợp lệ không (thay cho try-except)
            if not str_balance.isdigit() or not str_term.isdigit() or not str_rate.replace('.', '', 1).isdigit():
                print("Dữ liệu nhập không hợp lệ!")
                continue

            new_balance = int(str_balance)
            new_term = int(str_term)
            new_rate = float(str_rate)

            if new_balance <= 0 or new_term <= 0 or new_rate <= 0:
                print("Số tiền gửi, kỳ hạn hoặc lãi suất không hợp lệ!")
                continue

            saving_accounts.append({
                "account_id": new_id,
                "customer_name": new_name,
                "balance": new_balance,
                "term_months": new_term,
                "interest_rate": new_rate,
                "status": "active"
            })
            print("Mở sổ tiết kiệm thành công!")

        case "3":
            update_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()
            found = False
            for acc in saving_accounts:
                if acc["account_id"] == update_id:
                    found = True
                    if acc["status"] == "closed":
                        print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
                        break
                    
                    new_name = input("Nhập tên khách hàng mới: ").strip()
                    if not new_name:
                        print("Tên khách hàng không được để trống")
                        break

                    str_balance = input("Nhập số tiền gửi mới: ").strip()
                    str_term = input("Nhập kỳ hạn mới theo tháng: ").strip()
                    str_rate = input("Nhập lãi suất năm mới: ").strip()

                    if not str_balance.isdigit() or not str_term.isdigit() or not str_rate.replace('.', '', 1).isdigit():
                        print("Dữ liệu nhập không hợp lệ!")
                        break

                    new_balance = int(str_balance)
                    new_term = int(str_term)
                    new_rate = float(str_rate)

                    if new_balance <= 0 or new_term <= 0 or new_rate <= 0:
                        print("Số tiền gửi, kỳ hạn hoặc lãi suất không hợp lệ!")
                        break

                    acc["customer_name"] = new_name
                    acc["balance"] = new_balance
                    acc["term_months"] = new_term
                    acc["interest_rate"] = new_rate
                    print("Cập nhật thông tin sổ tiết kiệm thành công!")
                    break
            if not found:
                print("Không tìm thấy mã sổ tiết kiệm!")

        case "4":
            close_id = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").strip().upper()
            found = False
            for acc in saving_accounts:
                if acc["account_id"] == close_id:
                    found = True
                    acc["status"] = "closed"
                    print("Tất toán sổ tiết kiệm thành công!")
                    break
            if not found:
                print("Không tìm thấy mã sổ tiết kiệm")

        case "5":
            calc_id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()
            found = False
            for acc in saving_accounts:
                if acc["account_id"] == calc_id:
                    found = True
                    if acc["status"] == "closed":
                        print("Không thể tính lãi cho sổ tiết kiệm đã tất toán")
                        break
                    interest = acc["balance"] * acc["interest_rate"] / 100 * acc["term_months"] / 12
                    total = acc["balance"] + interest
                    print(f"Tiền lãi dự kiến: {interest}")
                    print(f"Tổng tiền nhận khi đến hạn: {total}")
                    break
            if not found:
                print("Không tìm thấy mã sổ tiết kiệm")

        case "6":
            check_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()
            str_months = input("Nhập số tháng thực gửi: ").strip()
            
            if not str_months.isdigit():
                print("Số tháng thực gửi không hợp lệ!")
                continue
                
            months = int(str_months)
            if months <= 0:
                print("Số tháng thực gửi không hợp lệ!")
                continue

            found = False
            for acc in saving_accounts:
                if acc["account_id"] == check_id:
                    found = True
                    if acc["status"] == "closed":
                        print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                        break
                    if months < acc["term_months"]:
                        rate = 0.5
                        print("Khách hàng rút trước hạn, áp dụng lãi suất 0.5%/năm")
                    else:
                        rate = acc["interest_rate"]
                        print("Khách hàng đủ kỳ hạn, áp dụng lãi suất đúng hạn")
                    
                    interest = acc["balance"] * rate / 100 * months / 12
                    total = acc["balance"] + interest
                    print(f"Tiền lãi thực nhận: {interest}")
                    print(f"Tổng tiền thực nhận: {total}")
                    break
            if not found:
                print("Không tìm thấy mã sổ tiết kiệm")

        case "7":
            print("Thoát chương trình.")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")