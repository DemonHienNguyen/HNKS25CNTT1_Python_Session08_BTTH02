""" 
    Input: 
        + Nhập lựa chọn của menu - Choose 
        + Chức năng 1:
            - Nhập tên shop
            - Nhập sản phẩm
            - nhập mô tả sản phẩm
            - Danh sách từ khóa tìm kiếm, cách nhau bởi dấu phẩy
        + Chức năng 3:
            - Cho người dùng nhập mã giảm giá hợp lệ
        + Chức năng 4: 
            - Cho người dùng nhập từ khóa cần tìm
    Output:
        + Chức năng 1:
            hiện thong tin cần được định dạng lại
        + Chức năng 2:
            Hiển thị tên tài shop ban đầu 
            Hiển thị shop sau khi được chuẩn hóa
        + Chức năng 3:
            Hiển thị thông báo
                + Hợp lệ và không hợp lệ vì lý do gì ?
        + Chức năng 4:
            Hiển thị những từ khóa xuất hiện trong bài
            
    Đề xuất giải pháp:
        + Ta sẽ sử dụng vòng lặp while được sử dụng trong menu
        + Sử dụng match - case cho từng trường hợp của lựa chọn đó
        + NẾU NHẬP SAI DỮ LIỆU HOẶC NHẬP KHÁC MENU 
        => Thông báo không có chức năng đó và cho người dùng nhập lại
        + Còn lại các chức năng ta sử dụng String Method cũng như sử dụng 
        If Elif Else để xét trường hợp
    Thiết kế thuật toán:
        + Ta sẽ để người dùng nhập lựa chọn menu cần phải nhập
        + NẾU LỰA CHỌN MENU KHÔNG PHẢI LÀ SỐ HAY KHÁC CHỨC NĂNG
        = > THÔNG BÁO LỰA CHỌN KHÔNG HỢP LỆ VÀ YÊU CẦU NHẬP LẠ
        + Chức năng 1:
            cho người dùng nhập các giá trị như :
            - Nhập Tên shop : 
            + NẾU TÊN SHOP RỖNG HAOWCJ CHỈ CHỨA KHOẢNG TRẮNG:
            => THÔNG BÁO TÊN SHOP KHÔNG ĐƯỢC ĐỂ TRỐNG 
                + CHO NGƯỜI DÙNG NHẬP LẠI
            - Nhập tên sản phẩm 
            + NẾU TÊN SẢN PHẨM CỦA NGƯỜI DÙNG RỖNG HOẶC CHỨA KHOẢNG TRẮNG
            => THỐNG VÁO TIÊU ĐỀ KHÔNG ĐƯỢC TRỐNG
                + CHO NGƯỜI DÙNG NHẬP LẠI
            - nhập mô tả sản phẩm
            + NẾU MÔ TẢ SẢN PHẨM RỖNG HOẶC CHỨA KHOẢNG TRẮNG:
            => THÔNG BÁO NGƯỜI DÙNG: MÔ TẢ SẢN PHẨM KHÔNG ĐƯỢC ĐỂ RỖNG 
            - Danh mục sản phẩm:
            + NẾU DANH MỤC SẢN PHẨM RỖNG HOẶC KHOẢNG TRẮNG:
            => THÔNG BÁO NGƯỜI DÙNG: DANH MỤC SẢN PHẨM KHÔNG ĐƯỢC ĐỂ TRỐNG
            + Nhập danh sách từ khóa tìm kiếm, cách nhau bởi dấu phẩy

        + Sau khi nhập xong sẽ hiển thị như sau:
            - Tên shop sau khi loại bỏ khoảng trắng đầu và cuối
            - Tên sản phẩm sau khi loại bỏ khoảng trắng đầu và cuối, viết hoa chữ cái đầu mỗi từ
            - Mô tả sản phẩm sau khi loại bỏ khoảng trắng đầu và cuối
            - Độ dài mô tả sản phẩm
            - Danh mục sản phẩm sau khi chuẩn hóa khoảng trắng, chuyển hoá thành chữ thường
            - Danh sách từ khóa sau khi chuẩn hóa khoảng trắng
            - Số lượng từ khóa tìm kiếm
            - Mô tả sản phẩm được chuyển toàn bộ sang chữ thường
            - Mô tả sản phẩm được chuyển toàn bộ sang chữ hoa
        + Chức năng 2: Chuẩn hoắ tên tài khoản tik tok
            + sẽ hiển thị 
                - Tên shop ban đầu
                - Tên shop sau khi được chuẩn hóa
        + Chức năng 3: Kiểm tra
            + cho người dùng nhập một mã giảm giá
            có kiểm tra các trường như sau:
                    Mã giảm giá không được rỗng
                    Mã giảm giá không được chứa khoảng trắng
                    Mã giảm giá phải có độ dài từ 6 đến 12 ký tự
                    Mã giảm giá phải được viết hoa toàn bộ
                    Mã giảm giá chỉ được chứa chữ cái và chữ số
                    Mã giảm giá phải bắt đầu bằng chuỗi SALE
                    
            nếu hashtag hợp lệ ta hiển thị thông báo
            => Mã giảm giá hợp lệ
            => Sau đó thêm Hashtag vào trong danh sách Hashtag hiện tại của video và hiển thị danh sách mã giảm giá hiện tại.
            + Nếu không hợp lệ ta sẽ hiển thị lý do sao không hợp lệ !
            + chức năng 4: 
                Kiểm tra từ khóa đó có tồn tại trong mô tả hay không
                    + Có thì thay thế bằng từ khóa mới => Hiển thị mô tả sau khi đã được thay thế
                    => Hiển thị số lần khóa cần tìm xuát hiện trong mô tả
                    + Không thì thông pháp phù hợp cho người dùng
            + Chức năng 5:
                + Thông báo cho người dùng và kết thúc chương trình
"""
import time 
width = 48
has_input = False 
sale_total = ""
while True:
    try:
        choose = int(input(
        f"+================================================+\n"
        f"|{"HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPPEE".center(width, " ")}|\n"
        f"+================================================+\n"
        f"|{"1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê".ljust(width, " ")}|\n"
        f"|{"2. Chuẩn hóa tên shop".ljust(width, " ")}|\n"
        f"|{"3. Kiểm tra mã giảm giá hợp lệ".ljust(width, " ")}|\n"
        f"|{"4. Tìm kiếm và thay thé từ kháo trong mô tả sản phẩm".ljust(width, " ")}|\n"
        f"|{"5. Thoát chương trình".ljust(width, " ")}|\n"
        f"+================================================+\n"
        f"{"> Mời bạn chọn chức năng (1-5): ".ljust(25, " ")}"    
        ))
    except:
        print("Dữ liệu không hợp lệ vui lòng nhập lại !")
        continue
    
    match choose:
        case 1:
            print()
            print("Nhập dữ liệu")
            while True:
                name_shop = input("Vui lòng nhập tên cửa hàng: ")
                if(not name_shop.strip()):
                    print("Lỗi ! Tên cửa hàng không được để trống")
                    continue 
                
                break
            
            while True:
                product_name = input("Vui lòng nhập tên sản phẩm: ")
                
                if(not product_name.strip()):
                    print("Tên sản phẩm không được để trống !")
                    continue 
                break 
            
            while True:
                product_description = input("Vui lòng nhập mô tả của sản phẩm: ")
                if(not product_description.strip()):
                    print("Mô tả sản phẩm không được rỗng")
                    continue 
                break
            while True:
                product_category = input("Vui lòng chọn danh mục sản phẩm: ")
                if(not product_category.strip()):
                    print("Danh mục sản phẩm không được để trống")
                    continue
                break 
            find_tag_list = input("Vui lòng nhập danh sách từ khóa tìm kiếm, cách nhau bởi dấu phẩy (VD: #Demon): ")
            
            print()
            print(
                f"+================================================+\n"
                f"{"HỆ THỐNG ĐỊNH DẠNG".center(width, " ")} \n"
                f"+================================================+\n"
                f"{"Tên shop: ".ljust(width, " ")}{name_shop.strip()} \n"
                f"{"Tên sản phẩm: ".ljust(width, " ")} {product_name.strip().title()} \n"
                f"{"Mô tả sản phẩm: ".ljust(width, " ")} {product_description.strip().capitalize()} \n"
                f"{"Độ dài mô tả sản phẩm: ".ljust(width, " ")} {len(product_description)} \n"
                f"{"Danh mục sản phẩm: ".ljust(width, " ")} {product_category.strip().capitalize()} \n"
                f"{"Danh sách từ khóa tìm kiếm: ".ljust(width, " ")} {find_tag_list.split(",")} \n"
                f"{"Số lượng từ khóa tìm kiếm: ".ljust(width, " ")} {len(find_tag_list.split(","))} \n"
                f"{"Mô tẩ sản phẩm được chuyển toàn bộ sang chữ thường: ".ljust(width, " ")} {product_description.strip().lower()} \n"
                f"{"Mô tẩ sản phẩm được chuyển toàn bộ sang chữ in hoa: ".ljust(width, " ")} {product_description.strip().upper()} \n"
                
            )
            has_input = True
            print()
        case 2:
            if(not has_input):
                print("Bạn chưa nhập tên tài khoản")
            else:
                print()
                print(
                    f"Tên cửa hàng lúc đầu: {name_shop} \n"
                    f"Tên cửa hàng sau khi được chuẩn hóa: {f"shop-{name_shop.strip().lower().replace(" ", "-")}" if("shop-" not in name_shop) else  f"{name_shop.strip().replace(" ", "-")}"} \n"
                    )
                print()
                
        case 3:
            if(not has_input):
                print("Bạn chưa nhập ở chức năng 1")
            else:
                print()
                print("Kiểm tra mã giảm giá hợp lệ")
                sale_input = input("Vui lòng nhập mã giảm giá: ")
                if(not sale_input):
                    print("Mã giảm giá không được rỗng")
                elif(sale_input.isspace()):
                    print("Mã giảm giá không được chứa khoảng trắng")
                elif(len(sale_input) > 12 or len(sale_input) <6):
                    print("Mã giảm giá chỉ lấy từ 6 đến 12 ký tự")
                elif(not sale_input.isalnum()):
                    print("Mã giảm giá chỉ được chứa số hoặc chữ")
                elif(not sale_input.startswith("SALE")):
                    print("Mã giảm giá phải bắt đầu từ SALE")
                else:
                    print("Mã giảm giá hợp lệ")
                    sale_total += f" {sale_input},"
                    print(sale_total)
                print()
        case 4:
            if(not has_input):
                print("Bạn chưa nhập ở chức năng  1")
            else:
                print()
                print("=== HỆ THỐNG TÌM THEO TỪ KHÓA ===")
                print()
                print(f"Nội dung cũ: {product_description}")
                print()
                key_word = input("Vui lòng nhập từ khóa cân tìm: ")
                if(product_description.count(key_word) == 0):
                    print(f"Không có từ khóa {key_word} ở trong mô tả video")
                else:

                    new_key_input = input("Vui lòng nhập từ khóa mới: ")
                    print(f"Số lần {key_word} xuất hiện trong mô tả video là: {product_description.count(key_word)}")
                    product_description = product_description.replace(key_word, new_key_input)
                    print(f"Đã thay thế {key_word} => {new_key_input}")
                    
                    print()
                    print(f"Nội dung mới: {product_description}")
                    print()
                print()
            
        case 5:
            message_end = "Cảm ơn vì đã sử dụng chương trình"
            for letter in message_end:
                print(letter, end = "", flush=True)
                time.sleep(0.06)
            break
        case _:
            print("Lựa chọn bạn không hợp lệ :> !")
            
    
    