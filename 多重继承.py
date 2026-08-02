#多重继承
class A:
    x = 520
    def hello(self):
        print('hello')  
class B:
    x = 888
    y = 1
    def hello(self):
        print('hello world!')
class C(A,B):
    pass
c = C()
print(c.x)#结果为hello，从左至右进行访问
print(c.y)#1
print(c.hello())#hello