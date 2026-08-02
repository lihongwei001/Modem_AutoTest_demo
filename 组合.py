class Dog:
    def say(self):
        print('汪汪汪')
class Cat:
    def say(self):
        print('喵喵喵')
class Turtle:
    def say(self):
        print("不积跬步无以至千里")
class Garden:
    m = 0
    t = Turtle()
    d = Dog()
    c = Cat()
    def say(self):
        self.t.say()#self的作用就是可以将实例对象和类的方法进行绑定  
        self.c.say()
        self.d.say()
g = Garden()
g.say()
print(g.t)
print(g.__dict__)#利用__dict__列出属性及其值，现在g中的属性为空返回{}
class M:
    x=100
    def set_x(self,v):
        x = v
m = M()
print(m.x)
m.set_x(120)#输出100，只是在set_x函数内部创建了一个局部变量x，和其类和对象都没关系
print(m.x)
m.x = 120
print(m.x)
print(M.__dict__)
class N:
    pass
N.x = 110
N.y = 120
N.z = 'nihao'
print(N.x)
print(N.y)
print(N.z)
print(N.__dict__)