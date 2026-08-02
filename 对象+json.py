#面向对象 也是一种代码封装的方法
#对象具有属性和方法，属性是写在类里的变量，方法是写在类里的函数
class ReadDate:#类名首字母大写
#给类添加属性
        head = 1
        legs = 4
        eyes = 2
        shell = True
#添加方法 self要存在，作为一种参数进行传递
        def craw(self):
                print("yaoren")
        def run(self):
                print('ganjianpao')
        def eat(self):
                print('chidongxi')
        def sleep(self):
                print("zzz...")
t1 = ReadDate()
eyes = getattr(ReadDate(),'eyes')#通过getattr进行访问属性和方法
sleep = getattr(ReadDate(),'sleep')
print(sleep())
print(eyes)
print(t1.legs)
t1.sleep()
# 封装 添加静态属性和方法
#type()查看数据类型
#****类的反射****在python中类反射通过字符串形式的类名或属性来访问对应的类或属性，用python提供的内置函数使得可以通过字符串的形式动态的访问类和类的属性
# getattr(object,name,default)函数用于获取对象的属性
#第一个参数是类的对象，第二个参数是将要访问的属性或函数方法（加括号），第三个参数是若属性不存在返回的值
class ReadDate1:
        def __init__(self,name,age):
                self.name  = name
                self.age = age
        def get_name(self):
                return self.name
read = ReadDate1('张',18)
getattr(ReadDate1('张',18),'age')
name = getattr(ReadDate1('张',18),'name')#访问类的属性
print(name)
name1 = getattr(ReadDate1('张',18),'get_name')()#访问类的方法
print(name1)
print(getattr(ReadDate1('张',18),'sex','boy'))#若不存在sex这个属性则返回设定的boy默认值

def functions():
        list_data = ['北京','上海','武汉',"广州"]
        try:
                res1 = list_data[2]
                print(res1)
                # res2 = list_data[4]
                # print(res2)
        except Exception as e:
                print(f'出现未知错误，原因为{e}')
        else:
                print('若try代码块没有出行异常则执行这里的代码')
        finally:
                print('不管try代码块是否异常都执行该处代码')
functions()
#json序列化反序列化,开始前需要调用json模块
import json
#序列化
json_data ={
        'city': '南京',
        'city_code': '001',
        'province': '浙江'
}
print(type(json_data))
data_str = json.dumps(json_data,ensure_ascii=False)#通过json.dumps()将字典类型转换为字符串类型 
# ensure_ascii：用于设置是否仅使用 ASCII 字符
print(data_str)
print(type(data_str))
#反序列化
data_dict = json.loads(data_str)
print(data_dict)
print(type(data_dict))