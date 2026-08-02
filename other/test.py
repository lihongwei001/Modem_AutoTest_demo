# print('nihao')  #打印print函数需要进行换行，一行不能有两个prin函数
# print('1')
# #python中有比较严格的缩进
# print('ooo')#
# #python中的标点符号是英文的识别不来中文符号，符号非英文会报错
# #debug  解决bug过程
#debug方法：
#1在可能有问题的地方打上断点，debug后会执行到打断点之前（打断点的那一行开始暂时不运行）打断点在代码框左侧点击红点
#2调试
import random
from itertools import count

print('1')
print('2')
print('3')
print('4')
print('5')
#  '=’复制符号，‘==’作为等号
#变量名的命名规则：大驼峰-每个单词的首字母大写MyName，小驼峰-第二个字母开始单词首字母大写myName，下划线-全部小写单词用下划线间隔开
#python上没有比较严格的数字变量的数据类型不需要单独定义
#标识符 标识符范围>变量范围  标识符需要明了类的意思 命名规范：只能是数字，字母，下划线，组成，开头不能是数字，不能出现关键字（内部存在的）
#查看关键字
import keyword
print(keyword.kwlist)#关键字的大小写有区分
#数值类型：int，float，bool，complex（复数，实部虚部）
a = 3.1E5#float类型
print(a)
print(type(a))
#bool类型
print(True)#首字母大写
print(True+1)
print(False+1)
print(type(True))
#复数的格式：a+bj

#六大数据类型：数值，字符串，字典，列表，元组，集合，字典
name = '''
zhangsan
lisi
wangwu
maliu
'''#三个单引号可以进行多行字符串的输入
print(name)
print('nihao \"lihuanying\"')#\为转义字符
#字符号链接用+  重复输出两次*2
#格式化输出
s='nihao'
d = 1
print('%s lihuanying,jin %d'%(s,d))
#利用format拼接或者输出
print("nihao {} huijiala".format('lihuanying'))
# a = 'ni'
# b = 'hao'
# print("{}{}".format(a,b))
# print('网址名：{name},地址:{url}'.format(name='baidu',url = 'www.baidu.com'))
# print(f'名字是{"张三"}，年龄是{18}')#利用f'{}'来对数据进行格式化输出，不用考虑数据类型，内部外部的单引号和双引号要有区别
#运算符=-*/   //取整 %取余 **幂次
#运算符的优先级：由高到低** , */%// , +-同一级的从左往右进行计算
#赋值运算符 = += -= *- /= %= //= **=
# a=3
# b=2
# a += 2#等价于a = a+2
# b **= 3#等价于b=b**3
# print(a)
# print(b)
# print(6//2,5%2,3**2)
#转义字符 \n换行，\t制表符相当于一个tab键，\\反斜杠，\'单引号
print('ni\nhao\tlihuanying')
print('what\'s your name')#引用引号需要使用单引号
print('we\\er\nhe\tllo\nhe\'  llo\nhe\'\'llo')
print(123,end='')#print函数默认的是自动换行（即将换行符作为结束符），若不换行需要对end内容进行赋值
print(456)
#类型的转换：
# 数据结构类型str字符串，list列表，dict字典，tuple元组
#数值类型int整型，char字符串，float浮点，bool布尔，complex复数
a = 123
print(type(a))
print(type(str(a)))
s='123'
print(type(s))
print(type(int(s)))
#input() print()
#输入函数的特性：程序执行到input函数的时候等待用户输入，输入完成后再继续向下执行
# input接受输入后一般存储到变量里边方便使用input会把接收到的数据作为字符串进行处理
# name = input('请输入你的名字：')
# print(name)
# x = int(input('输入一个整数:'))#已经规定了输入数据的数据类型为整型
# print(x)
# X = float(input('输入一个浮点数:'))
# print(X)
#if判断
# if 1:#条件成立执行以下程序 非零和非空都为真 0和空都为假
#     print('True')
# print('ovre')#不管是否有为真都成立，由于缩进的缘故
# print(True+1)#True默认值为1，false默认值为0
# age = int(input('输入你的年龄：'))
# if(age>=18):
#     print("允许进入")
# else:
#     print('get out')
# print("程序结束")
#比较运算符  运算结果为true 或 false
#     == > < >= <= !=
#if语句进阶类型
    # if条件1:
    # elif条件2:
    # elif条件3:
    # ...
    # else:
# grade = int(input("输入你的成绩："))
# if(100 >= grade >= 90):
#     print("你是特优生")
# elif(80 <= grade <= 90):
#     print("你是优秀")
# elif(80 <= grade <= 60):
#     print("你是良好")
# elif(0 <= grade <= 60):
#     print("再接再厉")
# else:
#     print("成绩输入错误")
#if嵌套语句，利用缩进的不同进行
# has_ticks = 1
# if has_ticks:
#     print("请进行安检")
#     knife_length = float(input("输入刀具的长度："))
#     if(knife_length <= 20):
#         print("允许通过")
#     else:
#         print("dangerous")
# else:
#     print("请购买车票")
# has_money = True
# if has_money:
#     print("可以上车")
#     sit = True
#     if(sit == True):
#         print("有空座位")
#     else:
#         print("没有空座位")
# else:
#     print("不能上车")
#逻辑运算符 and or not
# print(not True)
# age = int(input('输入年龄值：'))
# if age>0 and age<=120:
#     print(f"年龄范围正确，年龄为{age}：")
# else:
#     print("不在年龄范围内")
# python_score = int(input("输入你的python成绩："))
# c_score = int(input("输入你的C语言成绩："))
# if(python_score>60 and c_score>60):
#     print("学生未挂科，good")
# else:
#     print("你挂科了，准备补考吧")
is_employee = True
if is_employee:
    print('in')
else:
    print('not in')
#三元表达式
# a = 1
# b = 2
# print(a if a>b else b)
# import random
# peo = int(input("请出拳：0-剪刀，1-石头，2布"))
# com = random.choice(['剪刀','石头','布'])
# print(f"电脑出拳是：{com}")
# if((peo == 0) and (com == '布')) or ((peo == 1) and (com == '剪刀')) or ((peo == 2) and (com == '石头')):
#     print("获得胜利")
# elif((peo == 0) and (com == '剪刀')) or ((peo == 1) and (com == '石头')) or ((peo == 2) and (com == '布')):
#     print("获得平手")
# else:
#     print("你输了")
#random.randint(0,2) 随机生成0-2的整数
#while循环
# i = 0;
# while i<=9:
#     print("i love you")
#     i += 1
# i = 1
# sum = 0
# while i<=100:
#     sum += i
#     i += 1
#     print(sum)
# i = 1
# sum = 0
# while i <= 100:
#     if(i % 2 == 0):
#         sum += i
#     i += 1
# print(sum)
# i = 1
# while i < 6:
#     print("*  "*i)
#     i += 1
# i = 1
# while i < 6:
#     j = 1
#     while j <= i:
#         print("* ",end='')
#         j += 1
#     print()
#     i += 1
# print()
# i = 1
# while i < 10:
#     j  = 1
#     while j<=i:
#         print('%d * %d = %d '%(i,j,i*j),end=" ")
#         j += 1
#     print()
#     i += 1
# print()
# range(start,end,step) (基本格式)，不写的话start默认值为0，step默认值为1

# for i in range(1,5,1):
#     print(i)
# sum = 0
# for i in range(1,101):
#     sum = sum + i
# print(f"1-100求和累加结果为：{sum}")
for i in range(1,10):
    for j in range(1,i+1):
        print(f"{i}*{j}={i*j}",end=' ')
    i += 1
    print()
#break中途退出结束循环,支队当前所在的循环起作用 continue结束当前循环，进行下一循环 只能在循环体内使用
a = 0
# while a<3:
#     a = a+1
#     print(a,end='')
#     break
# while a<5:
#     a = a+1
#     if a == 5:
#         break
#     print(a)
# else:
#     print('打印完成')
# i = 1
# while i<3:
#     print("hello")
#     j = 1
#     while j<5:
#         print("nihoa")
#         break
#         j += 1
#     i += 1
# a = "hello"
# print(type(a))     <class 'str'>
# b = b'hello'
# print(type(b))
# a = 'six'
# print(a)
# print(type(a))
# a1 = a.encode()#将字符串转化二进制数据流
# print(a1)
# print(type(a1))
# a2 = a1.decode()  进行解码，将字节流转化为字符串
name = 'nihao'
print(name[0])#索引从零开始
name2 = "afasdvfads"
print(name2[-1])#从后往前取从-1开始
print(name2[1:3])#切片的用法，利用切片[起始索引值:结束索引值:步长]前闭后开
print(name2[0:7:2])
print(name2[-1:-3:-1])#步长需要设置为负值
print(name2[-1:-3:1])#无法输出值，但不会报错
print(name2[1:20:1])#切片超出范围不会报错，一直取到有的最后一位
#字符串的查找
a = "hello world HHHHH"
print(a.find("e"))#利用函数.find()查找该字母第一次出现的索引值
print(a.find("l",5,10))#限定了查找的范围，索引下标值是从5-10
print(a.find("e",5,7))#返回不在范围内的值为-1
# print(a.index("h",1))#不会返回值，发出错误警告,程序错误
print(a.index("h",0,4))
print(a.count("l"))#查找字符串中l字母出现的个数
print(a.count("l",0,3))#指定计数的范围
print(a.replace("e","o"))#替换字符串中的字母l为o
print(a.split("l"))#以l作为分割，分为多个元素
print(a.capitalize())#将首字母转换为大写
print(a.upper())
print(a.lower())
print(a.title())#将每个单词的首字母转化为大写，其余均为小写
str = "hello python1"
print(str.islower())#判断字符串是否全由小写字母组成
print(str.isupper())
j = 0
for i in str:
    if i.isdigit():
        j += 1;
print(j)
print(str.startswith("h"))#判断是否是以h开头的字符串
print(str.endswith("1"))#判断是否是以1结尾的字符串
print("*".join(str))#在字符串每个字符后边插入一个*
b = "   ni hao c  "
print(b.lstrip())#删除字符串左边的空格
print(b.rstrip())
c = "\t123\n45\n6\t78"
print(c)
print(c.strip())#删除字符串前后（左右两侧）的空格或特殊字符。
#列表，可以存储多个数据
# li = [1,2,3,4,5,6,7,8,9]#每个元素用逗号隔开，用中括号包含所有元素
# print(li[0])#查询第一个字母，索引值从0开始
# for i in li:#列表是可迭代对象（可以通过for in 的形式遍历列表所有元素）
#     print(i,end="")
# li = [1,2,3,4,5,6,7,8,9]
# i = 0
# while i<len(li):
#     print(li[i],end="")
#     i += 1
li = [1,2,3,4,5,6,7,8,9]
# print(li[1])
# print(li)
# li.insert(1,90)#在下表为1的位置进行插入90
# print(li)
# t = "nihao"
# li.insert(2,t)
# print(li)#可以插入定义好的数
# li.append(123)#在字符串末尾添加元素
# print(li)
li.extend([1,2,3])#将需要添加的元素分为单个元素进行添加，添加到列表内
print(li)
li.extend("123")#将需要添加的元素分为单个元素进行添加，添加到列表内
print(li)
li[0] = 99#将索引下标为0的元素进行重新赋值
print(li)
li[0:8] = [11,22,33,44,55,66,77,88,99]#对列表内的多个元素进行重新赋值
print(li)
print(li[1:1])#结果为空
li[1:1] = [22,323,3443]#相当于就是将下标为1的位置前将元素进行插入，插入的元素只能是可迭代的对象
print(li)
# li[1:1] = -1
# print(li)#会报错，因为-3不是可迭代的对像
li[1:1] = [-1]
print(li)
li[1:1] = "009"#可以是列表或者字符串，都会以单个元素进行排列
print(li)
# del li  删除列表
# # print(li)
del li[0]#删除下表索引为0的元素
print(li)
del li[0:2]
print(li)#删除多个元素
#利用pop函数进行删除，删除对应下标的元素
li.pop()#默认是删除最后一个元素
print(li)
li.pop(2)#删除下表为2的那个元素
print(li)
#remove 删除对应值的元素
# li.remove(1)#删除第一个出现的该值
# print(li)
# # clear 删除所有元素
# li.clear()
# print(li)#返回值为空
# list = ["1","2","hello"]
# name = input("需要查找的元素是：")
# if name in list:
#     print('找到了')
# else:
#     print('未找到')
# print(list.count("1"))
# print(list.count("0"))#计数个数为0代表没有改元素
# if list.count("1"):
#     print("1在列表内")
# else:
#     print("1不在列表内")

#查找某元素的索引值，位置
nums = [1,2,3,4,5,6,7,8,9]
print(nums.index(3))#默认是在整个列表查询
print(nums.index(3,0,3))#限定了查找范围从[0,3)的索引下标
li = [2,1,3,9,5]
# print(li)
# li.reverse()#将列表的元素进行倒置
# print(li)
# li.sort()#默认从小到大排列列表的元素
# print(li)
# li.sort(reverse=True)#对列表元素进行从大到小进行排列，
# print(li)
# print(sorted(li))#pyth内建函数，默认从小到大排序,不改变原列表的顺序
# print(li)
# print([i ** 2 for i in li])#元素的值为表达式的值（i**2）
li = [2,1,3,9,5]
l2 = []
# for i in li:
#     l2.append(i*2)
# print(l2)
i = 0
# while i < len(li) + 1:
#     if i in li:
#         l2.append(i*2)
#     i += 1
# print(l2)
# #元组，( , , ,)元素不可被修改
# num_list = (1,2,3,4,5,6,7,8,9)
# print(num_list[0])
# print(num_list[-1])
# #num_list[0] = 0 会报错，元组不可以被修改内部元素，不支持项赋值，
# # del num_list[2] 报错，类型错误也不支持项删除操作
# t = (1)#不加逗号就是int类型不是元组
# print(type(t))
# t1 = (1,)#加上，就声明了为元组类型，为了区分于其他类型
# print(type(t1)
