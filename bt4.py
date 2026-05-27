secret_number = 79

for i in range(5):
    number = int(input('Nhập vào số may mắn của bạn:'))
    if(number == secret_number):
        print('Chúc mừng bạn đã đoán chính xác!')
        flag = 1
        break
    elif (number > secret_number):
        print('Số của bạn lớn hơn mã số may mắn')
    else:
        print('Số của bạn nhỏ hơn mã số may mắn')

if(flag == 0):
    print('Bạn đã đoán hết lượt!')

