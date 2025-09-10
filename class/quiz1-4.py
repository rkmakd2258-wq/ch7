# Animal (동물) 클래스를 만들어주세요
# 기능: eat()

# Dog 클래스를 만들고, Animal 클래스를 상속받으세요
# 기능 : bark()

# 마지막으로 Dog 객체를 만들고, 모든 기능을 실행하세요
# 실행결과) 
# 동물이 먹습니다.
# 강아지가 짖습니다.


class Animal:
    def eat(self):
        print('동물이 먹습니다.')

class Dog(Animal):
    def bark(self):
        print('강아지가 짖습니다.')

d = Dog()
d.eat()
d.bark()





# Book 클래스 - 기능 : read()
# Ebook 클래스 - 기능 : download()

class Book:
    def read(self):
        print('책을 읽습니다.')

class Ebook(Book):
    def download(self):
        print('전자책을 다운로드합니다.')

e = Ebook()
e.download()
e.read()




# Monster 클래스 - 기능:attack()
# Slime 클래스 - 기능 : jump_attack()

class Monster:
    def attack(self):
        print('몬스터가 기본 공격을 합니다!')

class Slime(Monster):
    def jump_attack(self):
        print('슬라임이 점프해서 몸통 박치기를 합니다!')

s = Slime()
s.attack()
s.jump_attack()
