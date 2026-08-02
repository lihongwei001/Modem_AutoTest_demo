class A:
    x = 520
    def hello(self):
        print('你好')
class B(A):#括号内即为指定的父类
    #pass
    x = 1
    def hello(self):
        print("hello word!")
b = B()
print(b.x)
print(b.hello())
print(isinstance(b,B))#isinstance用来判断一个对象是否属于某个类
print(isinstance(b,A))
#issubclass用于检测一个类是否是另一个类的子集
print(issubclass(A,B))
print(issubclass(B,A))
print(B.__dict__)  #可以进行内省，查询出属性名及其值，以字典的形式进行保存