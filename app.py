HOC_PHI = 60000
lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]

def dang_ky(ma_lop, ma_sv):
    for l in lop:
        if l["ma"] == ma_lop:
            if len(l["ds_sv"]) >= l["si_so"] or ma_sv in l["ds_sv"]:
                return False
            l["ds_sv"].append(ma_sv)
            return True
    return False

def xem_lop():
    tong = 0
    for l in lop:
        so_sv = len(l["ds_sv"])
        print(f'{l["ma"]} - {l["ten"]}: {so_sv}/{l["si_so"]}')
        tong += so_sv * HOC_PHI
    return tong

def tim_lop(ma):
    for l in lop:
        if l["ma"] == ma:
            return l
    return None

def chuyen_lop(ma_sv, lop_cu, lop_moi):
    cu = tim_lop(lop_cu)
    moi = tim_lop(lop_moi)
    if cu is None or moi is None:
        return False
    if ma_sv not in cu["ds_sv"]:
        return False
    if len(moi["ds_sv"]) >= moi["si_so"] or ma_sv in moi["ds_sv"]:
        return False
    cu["ds_sv"].remove(ma_sv)
    moi["ds_sv"].append(ma_sv)
    return True

if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")