# # #随机数的产生，用random.randint
# import random
# # computer = random.randint(1,3)
# # player = int (input("Enter your guess(1代表剪刀，2代表石头，3代表布):      "))
# # if player == computer:
# #     print(f"电脑出拳为{computer}")
# #     print("平局")
# # elif (player == 1 and computer == 3) or (player == 2 and computer == 1) or (player == 3 and computer == 2):
# #     print(f"电脑出拳为{computer}")
# #     print("你赢了")
# # else:
# #     print(f"电脑出拳为{computer}")
# #     print("win")
# #字典
# my_dict = {"name":"zhangsan", "age":18,"sex":"man"}
# print(my_dict)
# print(type(my_dict))
# print(my_dict["age"])
# my_dict["age"] = 10
# print(my_dict["age"])
# my_dict["local"] = "武汉"
# print(my_dict)
# my_dict.pop("age")
# print(my_dict)
# print(my_dict.get("name"))
# # print(my_dict["age"])   会报错
# for key in my_dict.keys():
#     print(key)
# for value in my_dict.values():
#     print(value)
# for key, value in my_dict.items():
#     print(key, value)
# str1 = "hello world and itcast and itheima and Python"
# print(str1.find('and'))
# print(str1.find('good'))
# print(str1)
# print(str1.replace('and', 'or'))
# list1 = str1.split()
# print(list1)
# print('__*__'.join(list1))
# print(','.join(list1))
# list1 = ["hello", "python", "itcast", "hello"]
# list1.append('nihao')
# print(list1)
# list1.pop(1)
# print(list1)
# list1[1] = 'chuntian'
# print(list1)
# print(list1[0])
# print(list1.count('hello'))
# print(len(list1))
# for i in list1:
#     print(i)
# list1 = ["red", "apples", "orange", "pink", "bananas", "blue", "black", "white"]
# newlist = []
# print(list1)
# for i in list1:
#     if i[-1] == 's' or i[-1] == 'e':
#         newlist.append(i)
# print(newlist)
# import random
# name_list = []
# for i in range(5):
#     name = input(f'请输入姓名{i+1}：')
#     name_list.append(name)
# num = random.randint(0,4)
# print(name_list[num])
# nums = [10, 20, 30, 40, 50]
# print(nums)
# for num in nums:
#     print(num + 10)
nums = [10, 20, 30, 40, 50]
i = 0
while i < len(nums):
    print(nums[i])
    nums[i] += 10
    i += 1
print(nums)
data_list = [
    {
        'desc':'用户名+密码+验证码 ok',
    'username':'13888888',
    'passward':'123456',
    'verify_code':'8888',
    'expect':'登陆成功'
    },
    {
    'desc':'用户名不存在',
    'username':'',
    'passward':'123456',
    'verify_code':'8888',
    'expect':'用户名不存在'
    },
    {
    'desc':'密码错误',
    'username':'13888888',
    'passward':'123123',
    'verify_code':'8888',
    'expect':'密码输入错误'
    }
]
new_list = []
for data in data_list:
    print(
   f"用户名:{data.get('username')},密码:{data.get('passward')},验证码:{data.get('verify_code')},预期结果:{data.get('expect')}"
    )
    t = (
        data.get('username'),data.get('password'),data.get('verify_code'),data.get('expect')
    )
    new_list.append(t)
    print(new_list)
#
# def say_hello():
#     """
#     打招呼的函数
#     :return:
#     """
#     print("hello")
#     print("hello")
#     print("hello")
#
#
# say_hello()#PEP 8的代码规范，在函数定义的前后留两个空行

# def sum(a,b):
#     a = float(input("输入你的第一个值"))
#     b = float(input("输入你的第二个值"))
#     c = a + b
#     print(c)
def test01():
    print(1)
    print('func1')
    print(2)


def test02():
    print(3)
    print('func2')
    test01()
    print(4)


print(5)
test02()
print(6)


# def bijiao():
#     A = float(input("请输入数字A："))
#     B = float(input("请输入数字B："))
#     if(A > B):
#         print(f"最大值是：{A}")
#     elif(A < B):
#         print(f"最大值是：{B}")
#     else:
#         print("两个数一样大")
#
#
# bijiao()
def get_max(a,b):
    if a > b:
        return a
    else:
        return b
    print("这一行不会执行。因为上边有return，停止代码运行")


print(get_max(22,22))

#
# def input_username():
#     username = input("请输入用户名：")
#     return username
# def input_passwd():
#     passwd = input("请输入用户密码：")
#     return passwd
# def login():
#     if input_username()== 'admin' and input_passwd() == "123456admin":
#         print("登陆成功")
#     else:
#         print("登录失败")
# login()
# import random
# num = random.randint(1,6)
# print(num)
# import tools
# print("求和操作")
# sum = tools.sum2_num()
# print(sum)
# from hm_message.send_message import send
# send()
# import tools
#
# print(tools.add_2_num(1, 2))
# print(tools.add_3_num(1, 2, 3))
# name = input("输入用户名：")
# age = input("输入年龄：")
# address = input("输入地址：")
# user_info = {'name':name,'age':age,'address':address}
# def print_user_info(user_info):
#     for key, value in user_info.items():
#         print(f"{key}:{value}")
#
# print_user_info(user_info)
# import random
#
# my_list = []
# def make_list():
#     for i in range(10):
#         my_list.append(random.randint(1,100))
#
#
# def my_max(list):
#     max_num = max(list)
#     return max_num
#
#
# if __name__ == '__main__':
#     for i in range(10):
#         my_list.append(random.randint(1,100))
# print(f"{my_max(my_list)}")
# def sum_test():
#     i = 0
#     sum = 0
#     n = int(input("请输入n的值："))
#     while i < n:
#         sum += (i+1)
#         i += 1
#         print(sum)
#
# sum_test()
my_list = [{'id':1,'money':10},{'id':2,'money':20},{'id':3,'money':30},{'id':4,'money':40}]
# def func():
#     for i in my_list:
#         if i.get('id') % 2 == 0:
#             i['money'] = i.get('money') + 10
#         else:
#             i['money'] = i.get('money') + 20
#
#
#     print(my_list)
#
#
# func()

a = 1
b = a
print(f'a:{a},id:{id(a)}')
print(f'b:{b},id:{id(b)}')
a = 2
print(f'a:{a},id:{id(a)}')
print(f'b:{b},id:{id(b)}')
my_list = [1,2,3]
my_list1 = my_list
print(f'list:{my_list},id:{id(my_list)}')
print(f'list1:{my_list1},id:{id(my_list1)}')
my_list[1] = 10
print(f'list:{my_list},id:{id(my_list)}')
print(f'list1:{my_list1},id:{id(my_list1)}')