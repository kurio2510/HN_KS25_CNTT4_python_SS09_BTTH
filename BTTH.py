branch_names = [
    "Highlands Nhà Thờ",
    "Highlands Bà Triệu",
    "Highlands Nguyễn Du",
    "Highlands Landmark 81",
    "Highlands Trần Hưng Đạo"
]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]

target_achieved = [True, True, False, True, False]

while True:

    print("""
===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
1. Hiển thị báo cáo doanh thu tổng hợp
2. Thống kê chi nhánh Cao nhất / Thấp nhất
3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
4. Thoát chương trình
================================================
""")
    choice = int(input("Nhập lựa chọn của bạn (1-4): "))

    #  CHỨC NĂNG 1 
    if choice == 1:
        print("\n===== BÁO CÁO DOANH THU TỔNG HỢP =====")
        print(f"{'CHI NHÁNH':35} {'DOANH THU (VNĐ)':20} {'TRẠNG THÁI'}")
        print("-" * 70)

        for i in range(len(branch_names)):
            status = "Đạt" if target_achieved[i] else "Không Đạt"

            print(
                f"{branch_names[i]:30} "
                f"{daily_revenues[i]:15,} "
                f"{status:>20}"
            )

        total_revenue = sum(daily_revenues)

        print("-" * 70)
        print(f"TỔNG DOANH THU TOÀN HỆ THỐNG: {total_revenue:,} VNĐ")

    #  CHỨC NĂNG 2 
    elif choice == 2:
        max_revenue = max(daily_revenues)
        min_revenue = min(daily_revenues)

        max_index = daily_revenues.index(max_revenue)
        min_index = daily_revenues.index(min_revenue)

        print("\n===== THỐNG KÊ DOANH THU =====")
        print(f"Chi nhánh doanh thu CAO NHẤT:")
        print(f"- {branch_names[max_index]}: {max_revenue:,} VNĐ")

        print(f"\nChi nhánh doanh thu THẤP NHẤT:")
        print(f"- {branch_names[min_index]}: {min_revenue:,} VNĐ")

    #  CHỨC NĂNG 3 
    elif choice == 3:
        failed_branches = []

        for i in range(len(branch_names)):
            if target_achieved[i] == False:
                failed_branches.append(branch_names[i])

        print("\n===== DANH SÁCH CƠ SỞ KHÔNG ĐẠT CHỈ TIÊU =====")
        print(failed_branches)

    #  CHỨC NĂNG 4 
    elif choice == 4:
        print("\nHệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
        break

    else:
        print("[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 4!")