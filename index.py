#Find the largest of three numbers
'''
a = int(input("Enter num1 :"))
b = int(input("Enter num2 :"))
c = int(input("Enter num3 :"))

if a>b and a>c:
    print("a is the largest number")
elif b>a and b>c:
    print(" b is the largest number")
else:
    print("c is the largest number")'''
'''
class
1.im:
object based
self parameter
commonly used

2.classmethod
class based
@classmethod keyword
cls parameter

3.staticmethod
independent of IM & cm
@staticmethod keyword
self, cls does not used here
for simple programs'''
# oops
#class - blue print or template or plan for obj...it contains methods, fun,variable..
# --------
# simple code:
# class serma:
#     name='durai'
#     age=89
#     weight=90
# g=serma()
# print(g.age)
# print(g.name)
# print(g.weight)
# *************************
# class serma:
#     def sum(self):
#         print("hello serma")
# s=serma()
# s.sum()

# contructor - instantly values initialized as soon as created...it is a spl M automaticaly called when its created.. __init__
# -------------
# class serma:
#     def __init__(self,name):
#         self.name=name

# s=serma('durai')
# print(s.name )

# class Student:
#     def __init__(self, name):
#         self.name = name   # object variable

#     def show(self):
#         print(self.name)

# s1=Student('serma')
# s1.show()
# s1 = Student("Ravi")
# s2 = Student("Anu")
# s1.show()
# s2.show()


# parameter - self, name, age....
# -----------

# there are 3 methods :
# ------------------------
# 1.insatnce M - self parameter
# 2.class M - @classmethod
# class serma:
#     color='white'
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age

#     @classmethod
#     def sum(self):
#         print("sermadurai")
# s1=serma()
# s1.sum()
# 3.static M - @staticmethod
# class serma:
#     color='white'
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age

#     @staticmethod
#     def sum():
#         print("sermadurai")
# s1=serma('logi',67)
# s1.sum()


# inheritance
# ---------------

# superkeyword() - used to call m and constructor of parent class from child cls......it avoids rewriting parent code....super() lets the child reuse the parent's logic
# -----------------
# class parent:
#     def __init__ (self,name):
#         self.name=name
    
# class child(parent):
#     def __init__(self,name,age):
#         super().__init__(name)
#         self.age=age

# s=child('serma',67)
# print(s.age,s.name)


# class parent:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
# class child(parent):
#     def __init__(self,name,age,weight,height):
#         super().__init__(name,age)
#         self.weight=weight
#         self.height=height
# s=child('serma',23,45,78)
# print(s.name)
# print(s.age)
# print(s.height)
# print(s.weight)

# encapsulation - hidding objs.....binding data & fun into a single unit.....it hides internal datas so no one can access or modify te datas......
                # why: to protect important data....to control who can r,w the data...to increase security
# -----------------
# access modifiers:
# 1.public
# 2.private
# 3.protected

# 1.public
# ----------
# class std:
#     def __init__(self):
#         print('logi')

# s=std()

# 2.protected - varibles can be used only in the class or sub class and we can not use that in ather cls
# -----------
# class parent:
#     def __init__(self):
#         self._name='logi'
# class child(parent):
#     def __init__(self):
#         self._name='serma'
# s=parent()
# w=child()
# print(w._name)
# print(s._name)

# private=>(_ _)
# ----------
# access/control:
# --------
# 1.getter 
# 2.setter

# class std:
#     def __init__(self):
#         self.name='serma'
#         self.place='chennai'
#         self.__salary=8000000

# s=std()
# print(s.name)
# print(s.place)
# print(s._std__salary)
        
# setter/getter
class std:
    def __init__(self,name,age):
        self.__name = name
        self.age = age

    def setter(self):
        self.__name=NAME
        
    def get(self):
        return self.__name

s= std('serma',78) #setter
print(s.get()) #getter
print(s.age)
