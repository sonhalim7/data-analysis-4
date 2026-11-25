# ==================== CHAPTER 1 =============================
# 클래스: 설계도 (붕어빵 틀)
# 객체 / 인스턴스: 설계도로 만든 실물 (구워낸 붕어빵)
# 속성(attribute): 객체가 가진 데이터 (붕어빵의 속·크기)
# 메서드(method): 객체가 할 수 있는 동작 (함수인데 클래스 안에 있는 것)


class Dog:
    def __init__(self, name, age):
        self.name = name  # 속성: 이름
        self.age = age  # 속성: 나이

    def bark(self):  # 메서드: 짖기
        print(f"{self.name}: 멍멍!")


d = Dog("바둑이", 3)  # 객체 만들기(인스턴스화)
print(d.name, d.age)
d.bark()

# __init__ — 객체가 태어날 때 자동 실행 => 딱 한 번 실행된다.
# self는 객체 자기자신이 된다. self에 name, age라는 붕어빵이 생긴 것
# 위의 식에서는 self 함수에 name, age라는 변수를 넣은 걸 Dog라고 만들었다.
# d = Dog("바둑이", 3)
# name = 바둑이, age = 3, self = 함수 d가 된다.
# bark(self) = self에 있는 변수를 가져다 쓴다.
# self.name = name(바둑이)로 두었끼 때문에
# d.bark = 바둑이: 멍멍!이 나온다.

# 메서드의 첫 번째 매개변수는 항상 self로 준다.


class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        print(f"{self.name}(이)가 짖어요: 멍멍!")


a = Dog("바둑이")
b = Dog("초코")
a.bark()
b.bark()
print(a.name, b.name)


class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        # BankAccount에 들어간 변수를 다른 함수에 사용할 수 있게 한다.

    def deposit(self, amount):
        self.balance += amount
        print(f"{amount}원 입금 \u2192 잔액 {self.balance}원")  # /u2192 = ->
        # deposit 함수 balance 금액에 amount를 + 해라

    def withdraw(self, amount):
        if amount > self.balance:
            print("잔액이 부족합니다.")
        else:
            self.balance -= amount
            print(f"{amount}원 출금 \u2192 잔액 {self.balance}원")
        # withdraw 함수의 amout가 BankAcount의 balance 보다 많으면 잔액부족 안내 출력
        # 적으면 balance에서 amount만큼 감액


acc = BankAccount("지우", 10000)
acc.deposit(5000)
acc.withdraw(3000)
acc.withdraw(99999)


# ******** 실습 문제1 ***********
# 1. 반지름을 받아 넓이를 돌려주는 Circle 클래스를 만들어 보세요. 넓이 = 3.14 * 반지름 * 반지름 .
# Circle(5).area() 는 78.5 .
# 2. name , hp (체력)를 가진 Monster 클래스를 만들고, attack(damage) 메서드로 체력을 깎아 보세요.
# 3. 위 Counter 에 reset() 메서드를 추가해 count 를 0으로 되돌려 보세요.


class Circle:  # Circle class 만들기
    def __init__(self, radius):  # init을 이용해 circle에 넣을 반지름 정의
        self.radius = radius  # 다른 함수에도 radius를 사용하게 한다.

    def area(self):  # self를 넣어 init에 있는 변수를 사용한다.
        print(
            f"넓이: {3.14 * self.radius * self.radius}"
        )  # circle에서 준 radius를 그대로 사용한다.


Circle(5).area()  # radius를 5로 하여 계산한다.


class Monster:  # 몬스터 클래스를 만든다.
    def __init__(self, name, hp):  # Monster에 name, hp 변수를 추가한다.
        self.name = name
        self.hp = hp  # name과 hp를 다른 함수에도 사용할 수 있게 한다.

    def attack(
        self, damage
    ):  # name, hp를 사용할 수 있는 attack 함수 damage는 attack 함수에서만 사용 가능
        print(
            f"{self.name}가 데미지를 {damage} 받아 채력이 {self.hp - damage} 남았습니다."
        )


Mon = Monster("덕춘이", 10000)  # name과 hp 숫자 줌
Mon.attack(100)  # damage 100으로 줌


class Counter:
    def __init__(self):
        self.count = 0

    def increase(self):
        self.count += 1

    def show(self):
        print(f"현재 값: {self.count}")

    def reset(self):  # reset 메서드 추가
        self.count = 0
        print(f"초기화되어 값이 {self.count}되었습니다.")


c = Counter()
c.increase()
c.increase()
c.show()
c.reset()
c.increase()
c.show()

print("=" * 60)

# ========================= CHAPTER 2 ========================================
# 상속(inheritance)은 어떤 클래스가 다른 클래스의 속성·메서드를 그대로 물려받는 것


class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"{self.name}(이)가 소리를 냅니다.")


class Cat(Animal):  # Animal 을 물려받음 -> name을 사용가능
    def meow(self):
        print(f"{self.name}: 야옹~")


c = Cat("나비")
c.speak()  # 부모에게 물려받은 메서드
c.meow()  # 자식만의 메서드


# 오버라이딩 - 자식이 부모의 메서드를 같은 이름으로 다시 정의하면, 자식 걸로 덮어써진다.
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"{self.name}: (소리)")


class Dog(Animal):
    def speak(self):  # 오버라이딩
        print(f"{self.name}: 멍멍!")


class Cat(Animal):
    def speak(self):  # 오버라이딩
        print(f"{self.name}: 야옹~")


for a in [Dog("바둑이"), Cat("나비")]:
    a.speak()

# super() - 자식이 __init__ 을 새로 만들면 부모의 __init__ 이 안 불리고 부모가 설정하던 속성이 사라진다.
# 이때 super() 로 부모의 메서드를 명시적으로 불러준다.


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


class Student(Person):
    def __init__(self, name, age, school):
        super().__init__(name, age)  # 부모의 __init__ 호출
        self.school = school  # 자식만의 속성 추가

    def info(self):
        print(f"{self.name}({self.age}세) - {self.school}")


s = Student("지우", 16, "한빛고")
s.info()

# 캡슐화(encapsulation)- 객체 내부의 데이터를 바깥에서 함부로 바꾸지 못하게 보호하는 것
# _name (밑줄 하나): "내부용이니 밖에서 직접 건드리지 마세요"라는 약속. (강제는 아님)
# __name (밑줄 둘): 이름이 살짝 바뀌어(name mangling) 밖에서 접근이 실제로 막힌다.


# class Account:
#     def __init__(self, balance):
#         self.__balance = balance  # 밑줄 둘: 감춤

#     def deposit(self, amount):
#         self.__balance += amount

#     def get_balance(self):
#         return self.__balance


# acc = Account(1000)
# acc.deposit(500)
# print(acc.get_balance())
# print(acc.__balance)  # 밖에서 직접 접근 시도
# # AttributeError 발생


# 특수 메서드 - len(리스트) , print(값) 같은 파이썬 기본 문법을 내가 만든 객체에도 통하게 만드는 것
# __이름__ 형태 ex __len__
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __repr__(self):
        return f"Point({self.x}, {self.y})"


# __repr__ 개발자용 - 리스트 안에서 사용
# __str__ 읽기 좋은 형태로 출력

p = Point(3, 5)
print(p)  # __str__ 사용
print([Point(1, 2), Point(3, 4)])  # 리스트 안: __repr__ 사용


class Team:
    def __init__(self, members):
        self.members = members

    def __len__(self):  # len을 메서드 안에서도 사용가능
        return len(self.members)


t = Team(["지우", "민수", "하나"])
print(len(t))

# init - 객체 생성시 사용 - 초기 속성 설정
# __str__ - print(), str()에서 사용 - 사람이 읽기 좋은 문자열
# __repr__ - 리스트, 콘솔에서 사용 - 개발자용 표현
# __len__ - len() - 길이 반환
# __eq__ - ==비교 - 같은지 비교 규칙


# @property - 괄호를 붙여 부르는 대신, 속성처럼 쓰고 싶을 때 사용

# @property
# def fahrenheit(self):
# return self._celsius * 9 / 5 + 32

# print(temp.fahrenheit) # temp.fahrenheit() 대신 괄호 없이 속성처럼 사용

# ========================= 실습 3 =======================================
# 1. Animal 을 상속한 Bird 클래스를 만들고 speak() 를 "짹짹"으로 오버라이딩해 보세요.
# 2. Rectangle 클래스에 @property 로 area (넓이=가로×세로)를 속성처럼 만들어 보세요.
# 3. Point 에 __eq__ 를 추가해 두 점의 x, y 가 모두 같으면 True 가 나오게 해 보세요.


class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"{self.name}: (소리)")


class Bird(Animal):  # Bird Class에 Animal을 넣어준다.
    def speak(self):
        print(f"{self.name}: 짹짹")


Bird("덕순이").speak()


class Rectangle:
    def __init__(self, width, wide):
        self.width = width
        self.wide = wide

    @property
    def area(self):
        print(f"넓이 = {self.width * self.wide}")


Rectangle(13, 4).area


# 3. Point 에 __eq__ 를 추가해 두 점의 x, y 가 모두 같으면 True 가 나오게 해 보세요.
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, second):
        return second.x == self.x and second.y == self.y  # return에 기능을 담는다.


print()
