def main():
    print("===================================================")
    print("      KIOSK PHÂN LUỒNG Y KHOA TỰ PHỤC VỤ           ")
    print("===================================================\n")
    patient_name = input("1. Nhập họ và tên bệnh nhân (Ví dụ: Nguyễn Văn A): ").strip()
    
    try:
        patient_age = int(input("2. Nhập tuổi bệnh nhân (Ví dụ: 28): "))
        spo2_level = int(input("3. Nhập nồng độ oxy trong máu SpO2 % (Ví dụ: 96): "))
        heart_rate = int(input("4. Nhập nhịp tim - nhịp/phút (Ví dụ: 82): "))
    except ValueError:
        print("\n[LỖI]: Tuổi, SpO2 và Nhịp tim bắt buộc phải nhập định dạng số nguyên!")
        return

    has_insurance = input("5. Bạn có thẻ BHYT không? (Vui lòng chỉ gõ 'yes' hoặc 'no'): ").strip().lower()
    if spo2_level < 90 or heart_rate > 120:
        triage_status = "ĐỎ (Cấp cứu khẩn - Di chuyển ngay vào phòng hồi sức)"
    elif (90 <= spo2_level <= 95) or (100 <= heart_rate <= 120):
        triage_status = "VÀNG (Theo dõi sát - Chuyển tới khu vực kiểm tra y tế)"
    else:
        triage_status = "XANH (Khám thường - Xếp hàng theo thứ tự tự động)"
    if patient_age < 6 or patient_age >= 80:
        fee_amount = 0
        fee_note = "Miễn phí (Thuộc đối tượng ưu tiên độ tuổi)"
    elif has_insurance == "yes":
        fee_amount = 250000
        fee_note = "Giảm 50% (Đã áp dụng thẻ Bảo hiểm Y tế)"
    else:
        fee_amount = 500000
        fee_note = "Thu 100% (Giá gốc không áp dụng giảm trừ)"
    print("\n" + "="*50)
    print("             PHIẾU KHÁM BỆNH ĐIỆN TỬ              ")
    print("="*50)
    print(f" Họ và tên:       {patient_name.upper()}")
    print(f" Tuổi:            {patient_age} tuổi")
    print(f" Chỉ số sinh hiệu: SpO2: {spo2_level}% | Nhịp tim: {heart_rate} nhịp/phút")
    print(f" Phân loại BHYT:  {'Có thẻ BHYT' if has_insurance == 'yes' else 'Không có thẻ BHYT'}")
    print("-" * 50)
    print(f" KHUYẾN CÁO PHÂN LUỒNG: {triage_status}")
    print(f" TẠM ỨNG VIỆN PHÍ:      {fee_amount:,} VNĐ")
    print(f" Ghi chú hóa đơn:       ({fee_note})")
    print("="*50 + "\n")
    print("[SYSTEM LOG - METADATA INSPECTION]")
    print(f" -> Biến 'patient_name'  | Giá trị: '{patient_name}' | Kiểu: {type(patient_name)}")
    print(f" -> Biến 'patient_age'   | Giá trị: {patient_age} | Kiểu: {type(patient_age)}")
    print(f" -> Biến 'spo2_level'    | Giá trị: {spo2_level} | Kiểu: {type(spo2_level)}")
    print(f" -> Biến 'heart_rate'    | Giá trị: {heart_rate} | Kiểu: {type(heart_rate)}")
    print(f" -> Biến 'has_insurance' | Giá trị: '{has_insurance}' | Kiểu: {type(has_insurance)}")
    print(f" -> Biến 'triage_status' | Giá trị: '{triage_status}' | Kiểu: {type(triage_status)}")
    print(f" -> Biến 'fee_amount'    | Giá trị: {fee_amount} | Kiểu: {type(fee_amount)}")
    print("="*50)

if __name__ == "__main__":
    main()