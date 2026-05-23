doanh_thu = []

for chi_nhanh in range(3):
    ds_thang = []

    for thang in range(3):
        doanh_so = int(input(f"Nhập doanh thu Chi nhánh {chi_nhanh + 1}, tháng {thang + 1}: "))
        ds_thang.append(doanh_so)

    doanh_thu.append(ds_thang)
    
for chi_nhanh in range(3):
    for thang in range(3):
        print(
            f"Chi nhánh {chi_nhanh + 1}, tháng {thang + 1}: "
            f"{doanh_thu[chi_nhanh][thang]} triệu đồng"
        )