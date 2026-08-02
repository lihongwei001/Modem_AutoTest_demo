class C:
    def __init__(self,x,y):#利用__init__构造函数，在实例化对象的同时实现个性化定制
        self.x = x
        self.y = y
    def add(self):
        return self.y + self.x
    def mul(self):
        return self.y * self.x
c = C(2,3)
print(c.add())
print(c.mul())
print(c.__dict__)
d = C(4,5)
print(d.__dict__)
#重写  子类对父类进行覆盖
class D(C):
    def __init__(self,x,y,z):
        C.__init__(self,x,y)#直接用类C的属性定义
        self.z = z
    def add(self):
        return C.add(self) + self.z#调用未被绑定的类的方法
    def mul(self):
        return C.mul(self)* self.z
d = D(1,2,3)
print(d.add())
print(d.mul())
#钻石继承
class A:
    def __init__(self):
        print("a")
class B1(A):
    def __init__(self):
        super().__init__()#super函数可以去除重复，依赖于mro顺序排列
        print('b1')
class B2(A):
    def __init__(self):
        super().__init__()
        print('b2')
class E(B1,B2):
    def __init__(self):
        super().__init__()
        print('c')
e = E()
print(E.mro())#利用mro得到该类包含的所有方法
print(A.mro())
class ReadData:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def get_name1(self):
        return self.name#返回值需要print来打印出结果
    def get_name2(self):
        print(self.name)#直接在函数中定义了一个打印的方法
read = ReadData('小郑',19)
res1 = read.get_name1()
print(res1)
read = ReadData('小红',18)
res2 = read.get_name2()
