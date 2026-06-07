import json
import os

players = []
file_name = "data.json"

def calculate_stats(ban_thang, kien_tao):
    diem = (ban_thang * 2) + kien_tao
    danh_hieu = ""
    if diem > 40:
        danh_hieu = "Vàng"
    elif diem > 20:
        danh_hieu = "Bạc"
    else:
        danh_hieu = "Đồng"
    return diem, danh_hieu

def print_table(data):
    print("-" * 105)
    print(f"{'Mã CT':<10} | {'Tên cầu thủ':<25} | {'Số trận':<10} | {'Bàn thắng':<12} | {'Kiến tạo':<10} | {'Điểm':<6} | {'Danh hiệu':<10}")
    print("-" * 105)
    for p in data:
        print(f"{p['ma_ct']:<10} | {p['ten']:<25} | {p['so_tran']:<10} | {p['ban_thang']:<12} | {p['kien_tao']:<10} | {p['diem_thanh_tich']:<6} | {p['danh_hieu']:<10}")
    print("-" * 105)

def hien_thi_danh_sach():
    global players
    if os.path.exists(file_name):
        with open(file_name, 'r', encoding='utf-8') as f:
            players = json.load(f)
    print_table(players)

def them_cau_thu():
    ma_ct = ""
    while True:
        ma_ct = input("Nhập Mã CT: ")
        trung_ma = False
        for p in players:
            if p['ma_ct'] == ma_ct:
                trung_ma = True
                break
        
        if trung_ma == True:
            print("Mã CT đã tồn tại, vui lòng nhập lại!")
        else:
            break

    ten = input("Nhập Tên cầu thủ: ")
    
    so_tran = -1
    ban_thang = -1
    kien_tao = -1
    
    while True:
        try:
            so_tran = int(input("Nhập Số trận: "))
            ban_thang = int(input("Nhập Bàn thắng: "))
            kien_tao = int(input("Nhập Kiến tạo: "))
            
            if so_tran >= 0 and ban_thang >= 0 and kien_tao >= 0:
                break
            else:
                print("Lỗi: Các chỉ số phải >= 0")
        except ValueError:
            print("Lỗi: Vui lòng nhập số nguyên hợp lệ")
            
    diem, danh_hieu = calculate_stats(ban_thang, kien_tao)
    
    cau_thu_moi = {
        "ma_ct": ma_ct,
        "ten": ten,
        "so_tran": so_tran,
        "ban_thang": ban_thang,
        "kien_tao": kien_tao,
        "diem_thanh_tich": diem,
        "danh_hieu": danh_hieu
    }
    players.append(cau_thu_moi)
    print("Thêm mới thành công!")

def cap_nhat_cau_thu():
    ma_ct = input("Nhập Mã CT cần cập nhật: ")
    tim_thay = False
    
    for p in players:
        if p['ma_ct'] == ma_ct:
            tim_thay = True
            while True:
                try:
                    ban_thang = int(input("Nhập Bàn thắng mới: "))
                    kien_tao = int(input("Nhập Kiến tạo mới: "))
                    if ban_thang >= 0 and kien_tao >= 0:
                        break
                    else:
                        print("Lỗi: Các chỉ số phải >= 0")
                except ValueError:
                    print("Lỗi: Vui lòng nhập số nguyên hợp lệ")
            
            p['ban_thang'] = ban_thang
            p['kien_tao'] = kien_tao
            
            diem_moi, danh_hieu_moi = calculate_stats(ban_thang, kien_tao)
            p['diem_thanh_tich'] = diem_moi
            p['danh_hieu'] = danh_hieu_moi
            
            print("Cập nhật thành công!")
            break
            
    if tim_thay == False:
        print("Không tìm thấy cầu thủ!")

def xoa_cau_thu():
    ma_ct = input("Nhập Mã CT cần xóa: ")
    tim_thay = False
    
    for p in players:
        if p['ma_ct'] == ma_ct:
            tim_thay = True
            xac_nhan = input("Bạn có chắc muốn xóa? (y/n): ")
            if xac_nhan.lower() == 'y':
                players.remove(p)
                print("Đã xóa cầu thủ!")
            break
            
    if tim_thay == False:
        print("Không tìm thấy cầu thủ!")

def tim_kiem_cau_thu():
    keyword = input("Nhập Mã hoặc Tên cầu thủ cần tìm: ").lower()
    ket_qua = []
    
    for p in players:
        if keyword in p['ma_ct'].lower() or keyword in p['ten'].lower():
            ket_qua.append(p)
            
    if len(ket_qua) > 0:
        print_table(ket_qua)
    else:
        print("Không tìm thấy kết quả nào phù hợp.")

def sap_xep_danh_sach():
    print("1. Sắp xếp theo Điểm thành tích giảm dần")
    print("2. Sắp xếp theo Bàn thắng giảm dần")
    choice = input("Chọn tiêu chí sắp xếp (1-2): ")
    
    n = len(players)
    danh_sach_tam = players.copy()
    
    if choice == '1':
        for i in range(n - 1):
            for j in range(n - 1 - i):
                if danh_sach_tam[j]['diem_thanh_tich'] < danh_sach_tam[j+1]['diem_thanh_tich']:
                    temp = danh_sach_tam[j]
                    danh_sach_tam[j] = danh_sach_tam[j+1]
                    danh_sach_tam[j+1] = temp
        print_table(danh_sach_tam)
        
    elif choice == '2':
        for i in range(n - 1):
            for j in range(n - 1 - i):
                if danh_sach_tam[j]['ban_thang'] < danh_sach_tam[j+1]['ban_thang']:
                    temp = danh_sach_tam[j]
                    danh_sach_tam[j] = danh_sach_tam[j+1]
                    danh_sach_tam[j+1] = temp
        print_table(danh_sach_tam)
    else:
        print("Lựa chọn không hợp lệ.")

def thong_ke_theo_danh_hieu():
    danh_sach_vang = []
    danh_sach_bac = []
    danh_sach_dong = []
    
    for p in players:
        if p['danh_hieu'] == "Vàng":
            danh_sach_vang.append(p)
        elif p['danh_hieu'] == "Bạc":
            danh_sach_bac.append(p)
        elif p['danh_hieu'] == "Đồng":
            danh_sach_dong.append(p)
            
    print("\n--- DANH SÁCH CẦU THỦ DANH HIỆU VÀNG ---")
    print_table(danh_sach_vang)
    print("\n--- DANH SÁCH CẦU THỦ DANH HIỆU BẠC ---")
    print_table(danh_sach_bac)
    print("\n--- DANH SÁCH CẦU THỦ DANH HIỆU ĐỒNG ---")
    print_table(danh_sach_dong)

def dem_so_luong_danh_hieu():
    vang = 0
    bac = 0
    dong = 0
    
    for p in players:
        if p['danh_hieu'] == "Vàng":
            vang += 1
        elif p['danh_hieu'] == "Bạc":
            bac += 1
        elif p['danh_hieu'] == "Đồng":
            dong += 1
            
    print("\n--- THỐNG KÊ SỐ LƯỢNG ---")
    print(f"Danh hiệu Vàng: {vang} cầu thủ")
    print(f"Danh hiệu Bạc: {bac} cầu thủ")
    print(f"Danh hiệu Đồng: {dong} cầu thủ")

def hien_thi_max_min_danh_hieu():
    if len(players) == 0:
        print("Danh sách cầu thủ trống!")
        return
        
    max_diem = players[0]['diem_thanh_tich']
    min_diem = players[0]['diem_thanh_tich']
    
    for p in players:
        if p['diem_thanh_tich'] > max_diem:
            max_diem = p['diem_thanh_tich']
        if p['diem_thanh_tich'] < min_diem:
            min_diem = p['diem_thanh_tich']
            
    danh_sach_max = []
    danh_sach_min = []
    
    for p in players:
        if p['diem_thanh_tich'] == max_diem:
            danh_sach_max.append(p)
        if p['diem_thanh_tich'] == min_diem:
            danh_sach_min.append(p)
            
    print("\n--- CẦU THỦ NHIỀU DANH HIỆU NHẤT (ĐIỂM CAO NHẤT) ---")
    print_table(danh_sach_max)
    
    print("\n--- CẦU THỦ ÍT DANH HIỆU NHẤT (ĐIỂM THẤP NHẤT) ---")
    print_table(danh_sach_min)

def thoat_chuong_trinh():
    with open(file_name, 'w', encoding='utf-8') as f:
        json.dump(players, f, ensure_ascii=False, indent=4)
    print("Dữ liệu đã được lưu. Tạm biệt!")

def main():
    if os.path.exists(file_name):
        with open(file_name, 'r', encoding='utf-8') as f:
            global players
            players = json.load(f)

    while True:
        print("\n" + "="*40)
        print(" CHƯƠNG TRÌNH QUẢN LÝ CẦU THỦ ")
        print("="*40)
        print("1. Hiển thị danh sách cầu thủ")
        print("2. Thêm mới cầu thủ")
        print("3. Cập nhật thông tin cầu thủ")
        print("4. Xoá cầu thủ")
        print("5. Tìm kiếm cầu thủ")
        print("6. Sắp xếp danh sách cầu thủ")
        print("7. Thống kê cầu thủ theo danh hiệu")
        print("8. Thống kê số lượng cầu thủ theo danh hiệu")
        print("9. Hiển thị danh sách cầu thủ có nhiều/ít danh hiệu nhất")
        print("10. Thoát")
        print("="*40)
        
        chon = input("Chọn chức năng (1-10): ")
        
        if chon == '1': 
            hien_thi_danh_sach()
        elif chon == '2': 
            them_cau_thu()
        elif chon == '3': 
            cap_nhat_cau_thu()
        elif chon == '4': 
            xoa_cau_thu()
        elif chon == '5': 
            tim_kiem_cau_thu()
        elif chon == '6': 
            sap_xep_danh_sach()
        elif chon == '7': 
            thong_ke_theo_danh_hieu()
        elif chon == '8': 
            dem_so_luong_danh_hieu()
        elif chon == '9': 
            hien_thi_max_min_danh_hieu()
        elif chon == '10':
            thoat_chuong_trinh()
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 10.")

if __name__ == "__main__":
    main()