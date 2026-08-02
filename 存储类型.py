###字符串
s = 'ya'
print(f'nihao{s}')
print('nihao{}'.format(s))
print(f'nihao%s'%s)
str = 'nihao'
print(str)
###列表
list = [1,2,3,4,5,6]
list1 = ['ab,c','0']
list_str = ' '.join(list1)#用空格将列表内元素分隔开，单引号内为分隔开的符号
print(list_str)
print(list[2])
for lst in list:
    print(lst)
###字典
dict = {'name':'zhangsan','age':'20','sex':'boy'}
print(dict)
print(dict['name'])#打印key为name的键值
# print(dict['没有的key'])#会报错
print(dict.get('age','error'))#打印key为age的键值，若不存在key则返回error
for key,value in dict.items():
    print (f'{key};{value}')#打印key和value的值
#通过get方法取字典的值
print(dict.get('sex'))
print(dict.get('没有的key'))#返回值为none
 #for循环字典
for key,value in dict.items():
 print(key,value)
for key in dict:
   print(key,dict[key])
###元组
tuple = (1,2,3)
print(tuple)
print(tuple[1])
###集合通过{}连接，但不是键值对
set = {1,2,3,4,5}
