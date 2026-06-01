# Du lieu ban dau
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

# In Menu
while True:
    print(""" ===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====
1. Xem danh sách sổ tiết kiệm
2. Mở sổ tiết kiệm mới
3. Cập nhật thông tin sổ tiết kiệm
4. Tất toán hoặc xóa sổ tiết kiệm
5. Tính lãi dự kiến khi đến hạn
6. Kiểm tra điều kiện rút trước hạn
7. Thoát chương trình
""")
    choice = input("Nhap vao lua chon cua ban(1-7): ")
    if choice == "1":
        print("Danh sach so tiet kiem: ")
        print()
        if not saving_accounts:
            print("Danh sách sổ tiết kiệm hiện đang trống")
            continue
        for key,account in enumerate(saving_accounts,start=1):
            print(f"{key}. Ma so: {account["account_id"]} | Khach hang: {account["customer_name"]} | So tien gui: {account["balance"]} | Ky han: {account["term_months"]} | Lai suat: {account["interest_rate"]} | Trang thai: {account["status"]}")
        print()
    elif choice == "2":
        print("CHUC NANG MO SO TIET KIEM")
        account_id = input("Nhap ma so tiet kiem: ").strip().upper()
        # Kiem tra bo trong
        if account_id == "":
            print("Ma so tiet kiem khong duoc bo trong!")
            continue
        # Kiem tra trung
        is_duplicate = False
        for acc in saving_accounts:
            if acc["account_id"] == account_id:
                is_duplicate=True
                break

        if is_duplicate:
            print("Ma so tiet kiem da ton tai!")
            continue

        account_name = input("Nhap vao ten khach hang: ").strip()
        if account_name == "":
            print("Ten khach hang ko duoc de trong!")
            continue
        account_balance_ip = input("Nhap vao so tien gui: ").strip()
        account_term_ip = input("Nhap ky han gui (so thang): ").strip()
        account_rate_ip = input("Nhap lai suat nam (%nam): ").strip()
        rate_clean = account_rate_ip.replace(".", "", 1)
        if (not account_balance_ip.isdigit()) or (not account_term_ip.isdigit()) or (not account_rate_ip.isdigit()):
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue

        # Ep kieu
        account_balance = int(account_balance_ip)
        account_term = int(account_term_ip)
        account_rate = int(account_rate_ip)

       
        if account_balance <=0 or account_term <=0 or account_rate <=0:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue

        new_account ={
            "account_id":account_id,
            "customer_name": account_name,
            "balance":  account_balance,
            "term_months": account_term,
            "interest_rate": account_rate,
            "status": "active"
        }
        saving_accounts.append(new_account)
        print("Mở sổ tiết kiệm mới thành công!")
    elif choice == "3":
        print("\n=== CHỨC NĂNG CẬP NHẬT THÔNG TIN SỔ ===")
        search_id = input("Nhập mã số tiết kiệm cần cập nhật: ").strip().upper()
        
        target_account = None
        for acc in saving_accounts:
            if acc["account_id"] == search_id:
                target_account = acc
                break
                
        if target_account is None:
            print("Không tìm thấy mã số tiết kiệm cần cập nhật!")
        elif target_account["status"] == "closed":
            print("Không thể thao tác với sổ tiết kiệm đã tất toán!")
        else:
            print(f"-> Đang cập nhật cho tài khoản của: {target_account['customer_name']}")
            new_name = input("Nhập tên khách hàng mới (Bấm Enter để bỏ qua): ").strip()
            balance_str = input("Nhập số tiền gửi mới: ").strip()
            term_str = input("Nhập kỳ hạn mới: ").strip()
            rate_str = input("Nhập lãi suất mới: ").strip()
            
            rate_clean = rate_str.replace(".", "", 1)
            if (not balance_str.isdigit()) or (not term_str.isdigit()) or (not rate_clean.isdigit()):
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ! Hủy cập nhật.")
                continue
                
            balance = int(balance_str)
            term_months = int(term_str)
            interest_rate = float(rate_str)
            
            if balance <= 0 or term_months <= 0 or interest_rate <= 0:
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ! Hủy cập nhật.")
                continue
                
            if new_name != "":
                target_account["customer_name"] = " ".join(new_name.split()).title()
            target_account["balance"] = balance
            target_account["term_months"] = term_months
            target_account["interest_rate"] = interest_rate
            print("Cập nhật thông tin sổ tiết kiệm thành công!")
    elif choice == "4":
        print("\n=== CHỨC NĂNG TẤT TOÁN SỔ TIẾT KIỆM ===")
        delete_id = input("Nhập mã số tiết kiệm cần tất toán: ").strip().upper()
        
        target_account = None
        for acc in saving_accounts:
            if acc["account_id"] == delete_id:
                target_account = acc
                break
                
        if target_account is None:
            print("Không tìm thấy mã số tiết kiệm!")
        elif target_account["status"] == "closed":
            print("Sổ tiết kiệm này đã được tất toán từ trước đó!")
        else:
            target_account["status"] = "closed"
            print(f"Tất toán thành công sổ tiết kiệm của khách hàng: {target_account['customer_name']}")
    elif choice == "5":
        print("\n=== CHỨC NĂNG TÍNH LÃI DỰ KIẾN KHI ĐẾN HẠN ===")
        search_id = input("Nhập mã số tiết kiệm cần tính lãi: ").strip().upper()
        
        target_account = None
        for acc in saving_accounts:
            if acc["account_id"] == search_id:
                target_account = acc
                break
                
        if target_account is None:
            print("Không tìm thấy mã số tiết kiệm!")
        elif target_account["status"] == "closed":
            print("Không thể tính toán lãi trên sổ đã tất toán!")
        else:
            interest = (target_account["balance"] * target_account["interest_rate"] / 100) * (target_account["term_months"] / 12)
            total_received = target_account["balance"] + interest
            print(f"- Khách hàng: {target_account['customer_name']}")
            print(f"- Tiền gốc gửi: {target_account['balance']:,}đ")
            print(f"- Tiền lãi dự kiến nhận được: {interest:,.2f}đ")
            print(f"- Tổng số tiền nhận khi đến hạn: {total_received:,.2f}đ")
            
    elif choice == "6":
        print("\n=== CHỨC NĂNG KIỂM TRA ĐIỀU KIỆN RÚT TRƯỚC HẠN ===")
        search_id = input("Nhập mã số tiết kiệm kiểm tra: ").strip().upper()
        
        target_account = None
        for acc in saving_accounts:
            if acc["account_id"] == search_id:
                target_account = acc
                break
                
        if target_account is None:
            print("Không tìm thấy mã số tiết kiệm!")
        elif target_account["status"] == "closed":
            print("Không thể thao tác kiểm tra trên sổ đã tất toán!")
        else:
            actual_str = input("Nhập số tháng thực tế đã gửi: ").strip()
            if (not actual_str.isdigit()) or (int(actual_str) <= 0):
                print("Số tháng thực gửi không hợp lệ!")
                continue
                
            actual_months = int(actual_str)
            if actual_months < target_account["term_months"]:
                print("[RÚT TRƯỚC HẠN] Áp dụng mức lãi suất phạt rút trước hạn cố định 0.5%/năm.")
                interest = (target_account["balance"] * 0.5 / 100) * (actual_months / 12)
            else:
                print("[ĐÚNG/QUÁ HẠN] Đạt điều kiện hưởng toàn bộ lãi suất gốc ban đầu.")
                interest = (target_account["balance"] * target_account["interest_rate"] / 100) * (actual_months / 12)
                
            total_received = target_account["balance"] + interest
            print(f"- Tiền lãi thực nhận: {interest:,.2f}đ")
            print(f"- Tổng tiền thực tế nhận được: {total_received:,.2f}đ")
            
    elif choice == "7":
        print("Thoat chuong trinh. Hen gap lai!")
        break
    else:
        print("Vui long nhap lua chon tu 1 den 7")