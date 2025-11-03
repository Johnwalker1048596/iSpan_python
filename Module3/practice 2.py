import random

# 初始範圍（可自行調整）
low, high = 1, 100
secret = random.randint(low, high)

while True:
    try:
        guess = int(input(f"請輸入 {low} 到 {high} 之間的整數："))
    except ValueError:
        print("格式錯誤，請輸入整數。")
        continue

    # 檢查是否超出範圍
    if guess < low or guess > high:
        print("超出範圍請重新輸入")
        continue

    # 比大小並提示，同時收縮範圍
    if guess > secret:
        print("請輸入更小的數字")
        high = guess - 1
    elif guess < secret:
        print("請輸入更大的數字")
        low = guess + 1
    else:
        print("恭喜中獎")
        break
    

