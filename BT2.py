
transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

parts = transaction.split("|")

student_name = parts[0].strip().title()

course_code = parts[1].strip()

amount_value = int(parts[2].strip())

status = parts[3].strip().upper()

print(f"Học viên: {student_name}")
print(f"Khóa học: {course_code}")
print(f"Số tiền: {amount_value:,} VND")
print(f"Trạng thái: {status}")