import random
answer = random.randint(1, 100)


# # 終極密碼 讓使用者能夠重複猜數字，直到猜對為止
while True:
    user_input = int(input(f"Enter a number"))
    if user_input > answer:
        print("請輸入更小的數字")
    elif user_input < answer:
        print("請輸入更大的數字")
    elif user_input == answer
    print("恭喜中獎")
    break