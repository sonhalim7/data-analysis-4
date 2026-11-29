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


a = Point(3, 4)
b = Point(3, 4)

print(a == b)
print("=" * 60)
# ==========================================================================================
# 컴프리헨션과 표현식
result = []
for x in range(1, 6):
    result.append(x * x)
print(result)
# 기존 코드
# 컴프리헨션 방식을 사용하면 짧아진다.
squares = [x * x for x in range(1, 6)]
print(squares)

# 컴프리헨션에 if문을 넣으면 조건에 맞는 행만 출력한다.
evens = [x for x in range(1, 11) if x % 2 == 0]  # 짝수인 숫자만 출력
print(evens)

# 문자열을 뽑는 것도 가능하다
words = ["hello", "world", "python"]
upper = [w.upper() for w in words]
lengths = [len(w) for w in words]
print(upper)
print(lengths)

# 조건에 따라 다르게 고르고 싶을 땐 A if 조건 else B
nums = [1, 2, 3, 4, 5]
labels = ["짝수" if n % 2 == 0 else "홀수" for n in nums]
print(labels)

# 필터링(고를 때)의 if 는 뒤에: [x for x in a if x > 0]
# 값 고르기(if/else)의 if 는 앞에: [x if x > 0 else 0 for x in a]

# 컴프리헨션에 {}를 사용하면 디렉터리도 생성 가능하다.
squares_dict = {x: x * x for x in range(1, 6)}  # 제곱을 구한 디렉터리 생성
print(squares_dict)
fruits = ["사과", "바나나", "포도"]
prices = [1000, 3000, 5000]
menu = {f: p for f, p in zip(fruits, prices)}
print(menu)

# 컴프리헨션은 중복을 자동으로 없애준다. 그리고 셋은 정렬을 해주지 않는다.
nums = [1, 2, 2, 3, 3, 3, 4]
unique_squares = {x * x for x in nums}
print(unique_squares)

# 대괄호 대신 소괄호를 쓰면 제네레이터 표현식이 된다.
# 리스트는 결과를 메모리에 만들어두지만 제너레이터는 필요할 때 하나 씩 만들어낸다.
gen = (x * x for x in range(1, 6))
print(gen)  # 리스트가 아니라 제너레이터 객체
print(next(gen))  # next로 하나씩 꺼내기
for val in gen:
    print(val)  # for로 남은 값 전부 꺼내기
# sum 처럼 한 번 훑기만 하면 되는 경우 특히 좋아요
print(sum(x * x for x in range(1, 101)))

# 중첩 컨프리헨션 - for를 두 번 쓰면 이중 for도 한 줄로 표현된다.
pairs = [(x, y) for x in range(1, 3) for y in range(1, 3)]
print(pairs)

# 실습 문제 3
# 1. 1~20 중 3의 배수만 담는 리스트를 컴프리헨션으로 만들어 보세요.
# 2. 문자열 리스트 ["apple", "banana", "cherry"] 에서 길이가 6 이상인 단어만 골라 보세요.
# 3. {"a": 1, "b": 2, "c": 3} 의 값을 2배로 만든 새 딕셔너리를 컴프리헨션으로 만들어 보세요.
print()
third = [x for x in range(1, 21) if x % 3 == 0]
print(third)
str_list = ["apple", "banana", "cherry"]
long = [x for x in str_list if len(x) >= 6]
print(long)
a = {"a": 1, "b": 2, "c": 3}
# 디렉터리가 있다면 a.items()로 바로 꺼낸다.
double_dict = {v: m * 2 for v, m in a.items()}
print(double_dict)

print("=" * 60)
# ===============================================================================================
# 이터레이터와 제너레이터
# 이터레이터 -> '다음값'을 하나씩 꺼내 주는 장치를 iterator(반복자) 라고 한다.
# 제너레이터 -> '값을 하나씩 내주는 장치' 함수 안에서 return 대신 yield 를 쓰면, 그 함수는 제너레이터(generator)가 된다.

# 이터레이터
# for 문 = iter() 로 반복자 얻기 + next() 반복 호출 + StopIteration 만나면 멈추기. 이걸 파이썬이 알아서 해준다.
# nums = [10, 20, 30]
# it = iter(nums)  # iterator 얻기
# print(next(it))  # 다음 값 꺼내기
# print(next(it))
# print(next(it))
# print(next(it))  # 더 없으면 StopIteration


# 제너레이터
def count_up_to(n):
    i = 1
    while i <= n:
        yield i  # 값을 하나 내주고 잠깐 멈춤
        i += 1


for num in count_up_to(3):
    print(num)

# yield 는 '값을 하나 내주고, 여기서 잠깐 멈춰 있다가, 다음에 부르면 이어서 실행'하는 특별한 명령이다.

# 그렇다면 왜 제너레이터인가
# 리스트는 값을 전부 미리 만들어 메모리에 쌓아 둔다. 100만 개면 100만 개를 다 담는다.
# 반면 제너레이터는 요청할 때 하나만 만들고 버린다. 그래서 데이터가 아주 크거나, 끝이 없을 때 큰 힘을 발휘한다.


def squares_gen(n):
    for i in range(1, n + 1):
        yield i * i


gen = squares_gen(5)
print(list(gen))  # gen은 1을 담았다가 버리고 4 담았다가 버리고....
# 제너레이터는 한번 값을 꺼내면 빈다. -> 자판기기 때문에 음료를 다 꺼내면 자판기가 비어 새로 음료는 채우는 것과 같은 원리


# 해당 성질을 이용해 무한 시퀀스를 만들 수 있다. -> 값을 생성하고 버리기 때문에 값이 무한히 쌓이지 않는다.
def squares_gen(n):
    for i in range(1, n + 1):
        yield i * i


gen = squares_gen(5)
print(list(gen))
print()
# 실습 4
# 1. 1부터 n 까지 짝수만 내주는 제너레이터 even_gen(n) 을 만들어 보세요.
# 2. 리스트를 받아 거꾸로 하나씩 내주는 제너레이터를 만들어 보세요. (힌트: reversed() 또는 인덱스)
# 3. 무한히 2, 4, 8, 16, ... (2의 거듭제곱)을 내주는 제너레이터를 만들고 앞 5개만 뽑아 보세요.


def even_gen(n):
    for i in range(1, n + 1):
        if i % 2 == 0:
            yield i


gen = even_gen(5)
print(list(gen))


def list_gen(n):
    for item in reversed(n):  # 리스트 n을 뒤집은 item을 담는다.
        yield item  # yield로 item을 하나씩 꺼낸다.


gen = list_gen([1, 2, 3, 4])
print(list(gen))


def double_gen(n):
    for i in range(1, n + 1):
        yield 2**i


gen = double_gen(4)
print(list(gen))

print("=" * 60)
# ========================================================================================
# 5. 함수를 자유자재로
# 함수는 숫자나 문자열처럼 하나의 값입니다.. 그래서 변수에 담을 수도, 다른 함수에 인자로 넘길 수도 있습니다.
# 이런 성질을 '함수가 일급(first-class)이다'라고 합니다.


def square(x):
    return x * x


f = square  # 함수를 변수에 담기(괄호 없이!)
print(f(5))  # f 로 부르기


def apply(func, value):  # 함수를 인자로 받기
    return func(value)


print(apply(square, 4))

# 아주 간단한 함수를 def 없이 한 줄로 만드는 게 람다(lambda)라고 합니다. lambda 매개변수: 반환값 형태
double = lambda x: x * 2
print(double(10))  # 람다는 return을 사용하지 않습니다.
add = lambda a, b: a + b
print(add(3, 7))

# map, filter
# map 은 모든 값에 함수를 일괄 적용하고, filter 는 조건에 맞는 것만 걸러냅니다.
nums = [1, 2, 3, 4]
doubled = list(map(lambda x: x * 2, nums))  # 람다 함수를 이용해 x = x*2로 계산
print(doubled)  # map 함수로 nums의 모든 인자에 * 2 적용
nums2 = [1, 2, 3, 4, 5, 6]
evens = list(
    filter(lambda x: x % 2 == 0, nums2)
)  # 람다 함수를 이용해 x = x % 2로 계산(짝수만 뽑기)
print(evens)  # filter로 짝수 인수만 골라 출력

# sorted() 에 key=함수 를 주면 무엇을 기준으로 정렬할지 직접 정할 수 있어요
words = ["banana", "kiwi", "apple", "fig"]
by_length = sorted(words, key=len)  # key = len이므로 길이 순으로 정렬 (오름차순)
print(by_length)

students = [("지우", 85), ("민수", 92), ("하나", 78)]
by_score = sorted(
    students, key=lambda s: s[1], reverse=True
)  # s[1](점수)을 기준으로 내림차순으로 정렬
print(by_score)

# 클로져 - 함수가 값을 기억한다.
# 함수 안에서 함수를 만들어 돌려주면, 안쪽 함수는 바깥 함수의 변수를 기억합니다.
# 이 '기억하는 함수'를 클로저(closure)라고 합니다.


def make_multiplier(n):
    def multiplier(x):
        return x * n  # 바깥의 n 을 기억!

    return multiplier


times3 = make_multiplier(3)
times5 = make_multiplier(5)
print(times3(10))
print(times5(10))


def make_counter():  # make_counter로 count 만듬
    count = 0

    def counter():
        nonlocal count  # 바깥 count 를 수정하겠다는 선언
        count += 1
        return count

    return counter


c = make_counter()  # c를 실행할때마다 1씩 더해짐
print(c())
print(c())
print(c())

# 실습 5
# 1. 리스트 [3, -1, 4, -5, 2] 를 sorted 와 key 로 절댓값 기준 정렬해 보세요. (힌트: key=abs )
# 2. filter 와 람다로 문자열 리스트에서 'a'로 시작하는 단어만 골라 보세요.
# 3. make_adder(n) 클로저를 만들어 add10 = make_adder(10) 이 add10(5) == 15 가 되게 해 보세요.
print()
list_a = [3, -1, 4, -5, 2]
list_sort = sorted(list_a, key=abs)  # 절댓값 크기 기준 오름차순 정렬
print(list_sort)

str_list = ["abs", "apple", "banana", "ah-ha", "dudududu"]
