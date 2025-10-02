# class Car:
#     color = "black"
#     model = "KIA"
#     year = 2023
#
# car1 = Car()
# car2 = Car()
# car1.model="Chevrolet"
# print(car1.model)
# print(car2.model)


# class User:
#     def __init__(self,ism,yosh):
#         self.name = ism
#         self.age = yosh
#
#     def __str__(self):
#         return self.name
#
#     def __eq__(self, other):
#         return self.age == other.age
#
#     def __ne__(self, other):
#         return self.age != other.age
#
#     def __gt__(self, other):
#         return self.age > other.age
#
#     def __lt__(self, other):
#         return self.age < other.age
#
#     def __ge__(self, other):
#         return self.age >= other.age
#
#     def __le__(self, other):
#         return self.age <= other.age
#
# user1 = User("Sanjar", 26)
# user2 = User("Ali", 31)
# print(user1==user2)
# print(user1!=user2)
# print(user1>user2)
# print(user1<user2)
# print(user1>=user2)
# print(user1<=user2)
#
#
#
# class User:
#     def __le__(self, other):
#         return self.age <= other.age
#
#     def info(self):
#         return f"Ismi: {self.name} Yoshi: {self.age}"
#
# user1 = User("Sanjar", 26)
# user2 = User("Ali", 31)
# print(user2,info())


# class User:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#     @property
#     def info(self):
#         return f"Ismi: {self.name} \nYoshi: {self.age}"
#
# user = User("Sanjar", 26)
# print(user.info)
#

# def info(func):
#     def inner_func():
#         print("Funksiya")
#         func()
#         print("Ishlagandan keyin")
#     return inner_func
# @info
# def hisob():
#     print("Hisob")
# hisob()

# def check(func):
#     def inner_func(*args):
#         try:
#             return func(*args)
#         except Exception as e:
#             print(e.__class__.__name__)
#             print(e)
#     return inner_func
# @check
# def hisob(a,b):
#     return a+b
# print(hisob(10,"2"))


class User:
    def __init__(self,name,age,job,hour,hour__salary):
        self.name = name
        self.age =age
        self.job = job
        self.hour = hour
        self.hour_salary = hour__salary

    def daily_salary(self):
        return self.hour * self.hour_salary

    def info_day(self):
        return f"Sizning kunlik maoshingiz: {self.daily_salary()}"

    def info_week(self):
        week = self.daily_salary() * 5
        return f"Sizning haftalik maoshingiz: {week}"

    def info_month(self):
        month = self.daily_salary() * 22
        return f"Sizning oylik maoshingiz: {month}"

    def info_year(self):
        year = self.daily_salary() * 264
        return f"Sizning yilik maoshingiz: {year}"
user = User("Ali", 23, "Dizayner", 8, 87500)
print(user.daily_salary())


























































