pass_true = "123456"
count = 0

while count < 3:
    pass_word = input("Nhập mật khẩu: ")

    if pass_word == pass_true:
        print("Đăng nhập thành công!")
        break
    else:
        count += 1

        if count < 3:
            print("Mật khẩu sai, vui lòng nhập lại!")
        else:
            print("Tài khoản đã bị khóa!")