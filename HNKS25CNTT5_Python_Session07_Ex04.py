num_tickets_str = input("Nhập số lượng phiếu đăng ký: ").strip()

if not num_tickets_str.isdigit() or int(num_tickets_str) <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")
else:
    num_tickets = int(num_tickets_str)
    
    for i in range(num_tickets):
        print(f"\n--- Nhập phiếu đăng ký thứ {i + 1} ---")
        raw_input = input("Dữ liệu: ")
        
        parts = raw_input.split('|')
        if len(parts) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue
            
        name = parts[0].strip().title()
        course = parts[1].strip().title()
        student_id = parts[2].strip().upper()
        email = parts[3].strip().lower()
        
        if '@' not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue
            
        if len(student_id) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue
            
        course_code = course.upper().replace(" ", "-")
        confirmation_code = f"{student_id}_{course_code}"
        
        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print(f"Học viên: {name}")
        print(f"Khóa học: {course}")
        print(f"Mã học viên: {student_id}")
        print(f"Email: {email}")
        print(f"Mã xác nhận: {confirmation_code}")