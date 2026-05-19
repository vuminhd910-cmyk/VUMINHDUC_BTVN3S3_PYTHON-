print("--- PHÂN LOẠI ƯU TIÊN BỆNH NHÂN THEO TUỔI ---")

full_name = input("Nhập họ và tên đầy đủ bệnh nhân: ")
age = int(input("Nhập tuổi của bệnh nhân: "))
 
if full_name == "" : 
   print("Họ và tên bệnh nhân không được để trống")
elif age < 0 or age > 150 :
   print("Tuổi không hợp lệ")
else : 
   if  age < 6 : 
      type_patient = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám nhi"
   elif age >= 80 : 
      type_patient = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão Khoa"
   else : 
      type_patient = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh"


   # in phiếu khám kết quả 
print("Họ và tên bệnh nhân", full_name)
print("Tuổi cảu bênh nhân: ", age)
print("Phân loại bệnh nhân: ", type_patient) 

#  Phân tích Input / Output
# Input : # patient_name (Kiểu chuỗi - String): Họ và tên của bệnh nhân.
# age (Kiểu số nguyên - Integer): Tuổi của bệnh nhân.
# full_name : họ và tên của bệnh nhân 
# Output :
# Trường hợp dữ liệu hợp lệ: In ra Phiếu khám bệnh điện tử gồm đầy đủ Tên, Tuổi và Kết quả phân luồng tương ứng.
# Trường hợp dữ liệu lỗi : In ra một thông báo cảnh báo lỗi duy nhất và dừng chương trình, tuyệt đối không in phiếu khám.




