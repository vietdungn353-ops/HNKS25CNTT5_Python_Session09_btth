branch_names = [
    "Highlands Nha Tho",
    "Highlands Ba Trieu",
    "Highlands Nguyen Du",
    "Highlands Landmark 81",
    "Highlands Tran Hung Dao"
]

daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]
target_achieved = [True, True, False, True, False]

while True:
    choice = input("""
===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
1. Hiển thị báo cáo doanh thu tổng hợp
2. Thống kê chi nhánh Cao nhất / Thấp nhất
3. Lọc danh sách cơ sở kém
4. Thoát
Nhập lựa chọn (1-4): 
""")

    if choice.isdigit():
        choice = int(choice)

        match choice:
            case 1:
                total = 0
                print("\n--- BÁO CÁO DOANH THU ---")

                for i in range(len(branch_names)):
                    status = "Đạt" if target_achieved[i] else "Không đạt"
                    print(branch_names[i], "-", daily_revenues[i], "-", status)
                    total += daily_revenues[i]

                print("Tổng doanh thu:", total, "\n")

            case 2:
                max_value = max(daily_revenues)
                min_value = min(daily_revenues)

                max_index = daily_revenues.index(max_value)
                min_index = daily_revenues.index(min_value)

                print("\nChi nhánh cao nhất:", branch_names[max_index], "-", max_value)
                print("Chi nhánh thấp nhất:", branch_names[min_index], "-", min_value, "\n")

            case 3:
                failed_branches = []

                for i in range(len(branch_names)):
                    if target_achieved[i] == False:
                        failed_branches.append(branch_names[i])

                print("\nDanh sách cơ sở không đạt:")
                print(failed_branches, "\n")

            case 4:
                print("Tạm biệt!")
                break

            case _:
                print("Lỗi: nhập số từ 1-4!")

    else:
        print("Lỗi: phải nhập số!")