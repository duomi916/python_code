ch_data = input("請輸入國文成績:")
math_data = input("請輸入數學成績:")
eng_data = input("請輸入英文成績:")
print(f"{ch_data}:{math_data}:{eng_data}")
#print(type(ch_data))
sum = int(ch_data) + int(math_data) + int(eng_data) #老師說這邊是轉型成整數請問為何要這麼用呢?
#print(sum)
avg = sum / 3
# avg = float(sum) / 3 #老師說這邊是轉型成浮點數請問為何要這麼用呢?
# print(avg)
print(f"成績總分:{sum},平均成績:{avg:.3f}") 
