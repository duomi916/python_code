print(".......1.......")
# 建立
dict1 = {"name":"john",'code':5734, 'dept':'sales'}
print(dict1)
#再新增
dict1['one'] = "this is one"
print(dict1)
print(".......2.......") 

dict2 = {}
dict2['one'] = 'one'
dict2[2] = 'two'
print(dict2)

print(".......3.......")
#取值
print(dict1['code'])
print(dict2['one'])
# print(dict1['sample']) #會出錯error，因為沒有這個 key
print(dict1.get('sample')) #不會出錯，會回傳預設值為 None
print(dict1.get('sample', "NO"))#不會出錯，會回傳預設值為 NO
print(dict1.get('code', "NO"))#不存在，指定為No

print(".......4.......")#取值的用法?
# 修改
print(dict1)
dict1['name'] = 'Bill' 
print(dict1)   
print(".......5......")
print(dict1)
del dict1['name'] #刪除
print(dict1)

print(".......5......")#左拐請問什麼是左拐
# 取key，藉由key產生value
for key in dict1:
    #print(key)
    #print(dict1[key])
    print(f"{key}->{dict1[key]}")

print(".......7.....")
# 使用items()
for item in dict1.items():
   #print(item)
   print(f"{item[0]}->{item[1]}")

print(".......8.....")
# 使用items()
for key, value in dict1.items():
    print(f"{key}->{value}")


                  