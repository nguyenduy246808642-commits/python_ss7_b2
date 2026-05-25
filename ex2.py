# tring trong Python là immutable, strip() tạo chuỗi mới nên phải gán lại
# dấu - nằm trong mã khóa học PYTHON-01 không phải ký tự phân cách dữ liệu

# sửa code
transaction = "  nguYEn vAn a | PYTHON-01 | 15000000 | paid  "

transaction = transaction.strip()

parts = transaction.split("|")

student_name = parts[0].strip().title()
course_code = parts[1].strip().upper()

amount = int(parts[2].strip())

status = parts[3].strip().upper()

print("Học viên:", student_name)
print("Khóa học:", course_code)
print("Số tiền:", f"{amount:,} VND")
print("Trạng thái:", status)