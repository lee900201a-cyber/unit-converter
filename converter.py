def c_to_f(c):
    return round(c * 9 / 5 + 32,2)

if __name__ == "__main__":
    print("攝氏 25 度 =", c_to_f(25), "華氏")

def c_to_f(c):
    return c * 9 / 5 + 32

def km_to_miles(km):
    return round(km * 0.621371,2)

if __name__ == "__main__":
    print("攝氏 25 度 =", c_to_f(25), "華氏")
    print("10 公里 =", km_to_miles(10), "英里")

# 在原本的函式下方新增：
def kg_to_lbs(kg):
    return kg * 2.20462

if __name__ == "__main__":
    print("攝氏 25 度 =", c_to_f(25), "華氏")
    print("10 公里 =", km_to_miles(10), "英里")
    print("50 公斤 =", kg_to_lbs(50), "磅")

def kg_to_lbs(kg):
    if kg < 0:
        return "重量不可為負數"
    return round(kg * 2.20462, 2)

def c_to_f(c):
    return c * 9 / 5 - 32  # 故意寫錯公式