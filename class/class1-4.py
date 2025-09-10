# 사람 클래스 만들기
class Person:
    def eat(self):
        print('밥을 먹는다')
    def sleep(self):
        print('잠을 잔다')

# 학생 클래스 만들기
# 학생 클래스에도 eat과 sleep이라는 함수 추가하기
# student 클래스는 Person 클래스를 상속받아
# eat과 sleep을 물려받았음
class Student(Person):
    def study(self):
        print('학생은 공부를 한다')

# 학생 클래스에 함수 추가됐나 확인
stu = Student()
stu.eat() #부모가 물려준 함수를 그대로 사용
stu.sleep()

# 또 다른 자식 클래스 만들기
class Teacher(Person):
    def teach(self):
        print('학생들을 가르친다')

# 객체 생성
t = Teacher()
t.eat()
t.sleep() #부모가 물려준 함수 사용

# 학생 객체 생성
s = Student()
s.eat()  #부모가 물려준 기능
s.sleep()#부모가 물려준 기능
s.study()#자식에서 확장한 기능

# 교수 객체 생성
t = Teacher()
# eat과 sleep은 부모가 물려준 기능
t.eat()
t.sleep()
#자식에서 확장한 기능
t.teach()



# 동물 클래스 만들기
class Animal:
    def bark(self):
        print('동물이 소리를 낸다')

# 강아지 클래스 만들기
# 부모한테 물려받은 함수가 자식의 비즈니스와 맞지 않으면 함수를 재정의 할 수 있다
# => 메소드 오버라이드
class Dog(Animal):
    def bark(self):
        print('멍멍!')

dog = Dog()
dog.bark()


class Cat(Animal):
    def bark(self):
        print('야옹~')

cat = Cat()
cat.bark()





# 학생 클래스 만들기

class Student:
    
    school = '연희직업학교'

    def __init__(self, id, name):
        self.student_id = id
        self.student_name = name
        # self.school = '연희직업학교'
    def info(self):
        print(f'이름: {self.student_name} 학교: {self.school}')


# 학생 2명 만들기
# 객체 생성시 무조건 학생의 정보를 입력해야함!
# 모든 학생은 '연희직업학교'를 나온 학생이다
# 모든 학생의 공통 데이터 : 학교
s1 = Student(101, '둘리')
s1.info()
s2 = Student(120, '도우너')
s2.info()

# 클래스 변수 값 변경하기
Student.school = '파이썬 학교'

# 학생들의 학교를 확인
# 클래스 변수를 변경하면 모든 학생들의 정보가 한번에 변경된다
s1.info()
s2.info()



# 멤버변수로 school을 넣었을 때 ->
# 모든 객체가 똑같은 데이터를 가짐 -> 메모리 낭비

# 클래스변수로 school을 넣었을 때 ->
# 메모리에 딱 한번만 '연희직업학교'가 저장되고
# 모든 객체가 클래스 변수를 공유함

# 정리:
# 클래스 변수 - 모든 객체가 공유하는 데이터
# 인스턴스 변수 - 객체 고유의 데이터