# -*- coding: utf-8 -*-
"""파이썬 반복문 예제"""


def for_example():
    print("[for문 예제]")
    for i in range(1, 6):
        print(f"{i}번째 반복")



def while_example():
    print("\n[while문 예제]")
    count = 1
    while count <= 5:
        print(f"count = {count}")
        count += 1



def break_continue_example():
    print("\n[break / continue 예제]")
    for i in range(1, 11):
        if i == 3:
            continue
        if i == 8:
            break
        print(f"i = {i}")


if __name__ == "__main__":
    for_example()
    while_example()
    break_continue_example()


def my_max(a, b):
    if a >= b:
        return a
    return b


def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32


def my_min(lst):
    result = lst[0]
    for num in lst:
        if num < result:
            result = num
    return result


def add(a, b=10):
    """두 수 a, b를 더한 값을 반환한다."""
    return a + b


def multiply(a, b):
    return a * b


class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def grade(self):
        if self.score >= 90:
            return "A"
        if self.score >= 80:
            return "B"
        if self.score >= 70:
            return "C"
        if self.score >= 60:
            return "D"
        return "F"


class Calculator:
    def __init__(self):
        self.total = 0

    def add(self, n):
        self.total += n

    def subtract(self, n):
        self.total -= n

    def reset(self):
        self.total = 0

    def show(self):
        print(self.total)


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"안녕하세요, 제 이름은 {self.name}이고, 나이는 {self.age}살입니다.")


class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(amount, "원이 입금되었습니다. 현재 잔액:", self.balance)

    def withdraw(self, amount):
        if amount > self.balance:
            print("잔액이 부족합니다.")
        else:
            self.balance -= amount
            print(amount, "원이 출금되었습니다. 현재 잔액:", self.balance)


class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def info(self):
        print(f"제목: {self.title}, 저자: {self.author}, 페이지: {self.pages}쪽")


class Car:
    def __init__(self, brand, speed=0):
        self.brand = brand
        self.speed = speed

    def accelerate(self, amount):
        self.speed += amount
        print("현재 속도:", self.speed)


if __name__ == "__main__":
    print("my_max(3, 7) =", my_max(3, 7))
    print("celsius_to_fahrenheit(100) =", celsius_to_fahrenheit(100))
    print("my_min([5, 2, 8, 1, 9]) =", my_min([5, 2, 8, 1, 9]))
    print("add(3) =", add(3))
    print("multiply(3, 4) =", multiply(3, 4))

    s = Student("조예찬", 85)
    print(f"{s.name}: {s.grade()}")

    calc = Calculator()
    calc.add(10)
    calc.add(5)
    calc.show()

    person = Person("홍길동", 30)
    person.introduce()

    account = BankAccount("홍길동", 10000)
    account.deposit(5000)
    account.withdraw(2000)

    book = Book("파이썬 입문", "홍길동", 300)
    book.info()

    car = Car("MyBrand")
    car.accelerate(20)
