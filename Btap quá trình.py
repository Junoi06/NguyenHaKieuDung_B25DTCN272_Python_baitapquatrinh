students = [
    {"id": "SV001","ten": "Nguyen Van A","diem_toan": 8.5,"diem_ly": 7.0,"diem_hoa": 9.0,"diem_tb": 8.17,"xep_loai": "Gioi"},
    {"id": "SV002","ten": "Tran Thi B","diem_toan": 6.5, "diem_ly": 7.0, "diem_hoa": 6.0, "diem_tb": 6.5,"xep_loai": "Trung Binh"}
]

def xep_loai(tb):
    if tb < 5:
        return "Yeu"
    elif tb < 7:
        return "Trung Binh"
    elif tb < 8:
        return "Kha"
    else:
        return "Gioi"

# 1. hiển thị sv
def hien_thi():
    if len(students) == 0:
        print("Danh sach rong")
        return
    for sv in students:
        print(sv)

# 2. thêm sv
def them():
    ma = input("Nhap ma SV: ")
    for sv in students:
        if sv["id"] == ma:
            print("Ma sinh vien da ton tai")
            return
    ten = input("Nhap ten: ")
    toan = float(input("Nhap diem Toan: "))
    ly = float(input("Nhap diem Ly: "))
    hoa = float(input("Nhap diem Hoa: "))
    if toan < 0 or toan > 10:
        print("Diem khong hop le")
        return
    if ly < 0 or ly > 10:
        print("Diem khong hop le")
        return
    if hoa < 0 or hoa > 10:
        print("Diem khong hop le")
        return
    tb = round((toan + ly + hoa) / 3, 2)
    sv = {"id": ma,"ten": ten,"diem_toan": toan,"diem_ly": ly,"diem_hoa": hoa,"diem_tb": tb,"xep_loai": xep_loai(tb)}
    students.append(sv)
    print("Them thanh cong")

# 3. cập nhật sv
def sua():
    ma = input("Nhap ma SV can sua: ")
    for sv in students:
        if sv["id"] == ma:
            sv["diem_toan"] = float(input("Nhap diem Toan moi: "))
            sv["diem_ly"] = float(input("Nhap diem Ly moi: "))
            sv["diem_hoa"] = float(input("Nhap diem Hoa moi: "))
            sv["diem_tb"] = round((sv["diem_toan"] + sv["diem_ly"] + sv["diem_hoa"]) / 3,2)
            sv["xep_loai"] = xep_loai(sv["diem_tb"])
            print("Cap nhat thanh cong")
            return
    print("Khong tim thay sinh vien")

# 4. xóa sv
def xoa():
    ma = input("Nhap ma SV can xoa: ")
    for sv in students:
        if sv["id"] == ma:
            chon = input("Ban co chac muon xoa? (y/n): ")
            if chon.lower() == "y":
                students.remove(sv)
                print("Da xoa")
            return
    print("Khong tim thay sinh vien")

# 5. tìm sv
def tim():
    key = input("Nhap ma hoac ten can tim: ").lower()
    found = False
    for sv in students:
        if key == sv["id"].lower() or key in sv["ten"].lower():
            print(sv)
            found = True
    if not found:
        print("Khong tim thay")

# 6. sap xep
def sap_xep():
    print("1. Diem TB giam dan")
    print("2. Ten A-Z")

    chon = input("Nhap lua chon: ")

    if chon == "1":
        ds = sorted(
            students,
            key=lambda x: x["diem_tb"],
            reverse=True
        )

    elif chon == "2":
        ds = sorted(
            students,
            key=lambda x: x["ten"]
        )

    else:
        print("Lua chon khong hop le")
        return

    for sv in ds:
        print(sv)

# 7. thông kê
def thong_ke():
    gioi = 0
    kha = 0
    tb = 0
    yeu = 0

    for sv in students:
        if sv["xep_loai"] == "Gioi":
            gioi += 1
        elif sv["xep_loai"] == "Kha":
            kha += 1
        elif sv["xep_loai"] == "Trung Binh":
            tb += 1
        else:
            yeu += 1
    print("Gioi:", gioi)
    print("Kha:", kha)
    print("Trung Binh:", tb)
    print("Yeu:", yeu)

# 8. sv cao nhất/ thấp nhất 
def cao_thap():
    if len(students) == 0:
        print("Danh sach rong")
        return
    cao = max(students, key=lambda x: x["diem_tb"])
    thap = min(students, key=lambda x: x["diem_tb"])
    print("Sinh vien diem cao nhat:")
    print(cao)
    print("Sinh vien diem thap nhat:")
    print(thap)


# 9. phân loại
def phan_loai():
    for sv in students:
        print(sv["id"],"-",sv["ten"],"-",sv["xep_loai"])

while True:
    print("""===== MENU =====
    1. Hien thi danh sach
    2. Them sinh vien
    3. Cap nhat sinh vien
    4. Xoa sinh vien
    5. Tim kiem sinh vien
    6. Sap xep danh sach
    7. Thong ke hoc luc
    8. Sinh vien diem cao nhat/thap nhat
    9. Phan loai hoc luc
    0. Thoat
    ====================""")
    
    choice = input("Nhap lua chon: ")
    match choice:
        case "1":
            hien_thi()

        case "2":
            them()

        case "3":
            sua()

        case "4":
            xoa()

        case "5":
            tim()

        case "6":
            sap_xep()

        case "7":
            thong_ke()

        case "8":
            cao_thap()

        case "9":
            phan_loai()

        case "0":
            print("Ket thuc chuong trinh")
            break

        case _:
            print("Lua chon khong hop le")