import datetime
current_year = datetime.now().year

patient_name = input('Nhập tên bệnh nhân:').strip()
birth_year = int(input('Nhập năm sinh:'))
number_of_sick_days = int(input('Nhập số ngày bị bệnh:'))
body_temperature =float(input('Nhập nhiệt độ cơ thể (C):'))
cost = float(input('Nhập chi phí khám:'))
if patient_name == "":
    print(f'LỖI: Tên không hợp lệ')
    exit()
if birth_year < 1900 or birth_year > current_year:
    print(f'LỖI: Năm sinh không hợp lệ')
    exit()
if number_of_sick_days < 0:
    print(f'LỖI: Số ngày bị bệnh không hợp lệ')
    exit()
if body_temperature < 30 or body_temperature > 45:
    print(f'LỖI: Nhiệt độ không hợp lệ')
    exit()
if cost < 0:
    print(f'LỖI: Chi phí không hợp lệ')
    exit()

patient_age = current_year - birth_year
extra_fee = cost * 0.1
total_cost = cost + extra_fee

if body_temperature > 38 and number_of_sick_days > 3:
    patient_status = "Nguy hiểm"
elif body_temperature > 38:
    patient_status = "Sốt cao"
elif body_temperature > 37.5:
    patient_status = "Sốt nhẹ"
else:
    patient_status = "Bình thường"

if patient_status == "Nguy hiểm":
    if patient_age > 60:
        priority_level = "Cấp cứu"
    else:
        priority_level = "Ưu tiên cao"
else:
    priority_level = "Bình thường"

cost_rate = "Cao" if total_cost > 500000 else "Thấp"

print("\n" + "=" * 10 + " KẾT QUẢ " + "=" * 10)
print(f"Tên: {patient_name}")
print(f"Tuổi: {patient_age}")
print(f"Nhiệt độ: {body_temperature} C")
print(f"Số ngày bệnh: {number_of_sick_days}\n")

print(f"Tình trạng: {patient_status}")
print(f"Mức độ ưu tiên: {priority_level}\n")
print(f"Tổng chi phí: {total_cost} VND")
print(f"Mức chi phí: {cost_rate}")
