laptop = 0
phone = 0
tablet = 0

while True:
    print("1. Xem báo cáo tồn kho\n2. Nhập kho\n3. Xuất kho\n4. Cảnh báo hàng tồn kho thấp\n5. Thoát chương trình.")
    
    user_choice = int(input("Nhập vào lựa chọn của bạn: "))
    
    if user_choice <= 0 or user_choice >= 6:
        print("Nhập sai, vui lòng nhập lại!!!")
        continue
    
    if user_choice == 5:
        print("Thoát chương trình...")
        break
    
    # user_choice = 1
    if user_choice == 1:
        print("Người dùng chọn 1")
        print("Số lượng laptop hiện có là:",laptop)
        print("Số lượng phone hiện có là:",phone)
        print("Số lượng tablet hiện có là:",tablet)
        
        
    elif user_choice == 2:
        while True:
            print("Bạn muốn nhập hàng nào:\n1. Laptop\n2. Phone\n3. Tablet.")
            user_input = int(input("Nhập lựa chọn của bạn: "))
            
            if user_input < 1 or user_input > 3:
                print("Lựa chọn không hợp lệ!!!")
                continue
            
            quantity = int(input("Nhập vào số lượng bạn muốn thêm: "))
            
            if quantity <= 0:
                print("Số lượng nhập không hợp lệ!!!")
                continue
            
            if user_input == 1:
                laptop += quantity
            
            elif user_input == 2:
                phone += quantity
            
            else:
                tablet += quantity
                
            break
        
    elif user_choice == 3:
        print("Người dùng chọn 3")
        while True:
            print("Bạn muốn xuất hàng nào:\n1. Laptop\n2. Phone\n3. Tablet.")
            user_ouput=int(input("Nhập lựa chọn của bạn"))
            if user_ouput < 1 or user_ouput > 3:
                print("Lựa chọn không hợp lệ")
                continue
            delivery=int(input("NHập vào số lượng bạn muốn xuất:"))
            if delivery > laptop:
                  print("Không đủ hàng")
                  break
            if delivery > phone:
                  print("Không đủ hàng")
                  break
            if delivery > tablet:
                  print("Không đủ hàng")
                  break
    elif user_choice == 4:
        print("Người dùng chọn 4")
        if tablet < 10:
              print(f"([CẢNH BÁO] Mặt hàng tablet sắp hết(Chỉ còn lại{tablet} sản phẩm)")
              
        if laptop <10:
              print(f"([CẢNH BÁO] Mặt hàng laptop sắp hết(Chỉ còn lại{laptop} sản phẩm)")     
              
        if phone <10:
               print(f"([CẢNH BÁO] Mặt hàng phone sắp hết(Chỉ còn lại{phone} sản phẩm)")     
               continue
              
    