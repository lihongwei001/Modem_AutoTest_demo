#if 条件语句
age = 1
if age > 18:
    print('man')
else:
    print('child')
# 循环语句while,for
address = 'beijing'
for i in address:
    print(i)
n = 0
while n < 7:
    print(address[n])
    n = n+1
print(address[4])
#定义函数
def greet():
    #函数体
    print('这是一个函数')
#调用函数
greet()
#含参函数，可接受多个参数，参数也可以有默认值
def add_numbers(a,b):
    sum = a + b    #ab为形式参数
    print(sum)
add_numbers(1,5)   #1,5为实参，输入的数字
def add_numbers1(a = 1,b = 2):
    sum = a + b    #ab为形式参数
    print(sum)
add_numbers1()
#函数值返回用return
def add_numbers2(a ,b):
    sum = a + b    #ab为形式参数
    return(sum)
print(add_numbers2(0,1))
#可变数量的参数 运用*args或者**kwargs传入不确定数量的参数
#args以元组类型进行存储
def all(*args):
    print(args)
all(1,2,3)
# **kwargs 以字典方式进行存储
def all1(**kwargs):
    print(kwargs)
all1(a = 1,b = 2)   #输入的值以类似键值对的形式输入，用=连接一对值