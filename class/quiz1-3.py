# Bus 클래스를 만들어주세요
# 속성:노선번호, 누적 승객수
# 같은 버스에 승객을 여러번 태우면 누적 인원수가 계산됩니다

# 실행 결과)

class Bus:
    def __init__(self, line):
        self.bus_line = line
        self.cnt = 0
    
    def take(self, num):
        self.cnt = self.cnt + num
        print(f'{self.bus_line}번버스에 승객이 {num}명 탑승했습니다.')
        print(f'(총 {self.cnt}명)')

# 9번 버스에 승객 태우기
b1 = Bus(9)
b1.take(10)
b1.take(5)
# 11번 버스에 승객 태우기
b2 = Bus(111)
b2.take(3)
b2.take(6)



# Subway 클래스를 만들어주세요
# 속성: 노선번호, 누적승객수, 누적요금
# 1인당 요금: 500월
# 실행결과
# 2호선에 승객 5명이 탑승했습니다. (총 5명, 요금 7500원)


class Subway:
    # 매개변수의 기본값
    def __init__(self, line, fare=1500):
        self.subway_line = line
        self.passengers = 0
        self.fare = fare
        self.total_fare = 0

    def take(self, num):
        self.passengers += num
        # 누적 요금 계산하기
        self.total_fare = self.fare * self.passengers
        print(f'{self.subway_line}호선 승객 {num}명이 탑승했습니다.')
        print(f'총 {self.passengers}명, 요금 {self.total_fare}원')

s1 = Subway(2)
s1.take(5)
s1.take(3)

s2 = Subway(9)
s2.take(10)
s2.take(4)





# Account (예금) 클래스 만들어주세요
# 속성: 잔액
# 기능: 입금하기 / 출금하기
# 단, 출금시 예금이 부족하면 "잔액이 부족합니다"를 출력하세요

# 실행결과) 10000원 입금 완료. 현재 잔액: 10000원


class Account:
    def __init__(self):
        self.balance = 0

    def deposit(self, money):
        self.balance = self.balance + money
        print(f'{money}원 입금 완료. 현재 잔액: {self.balance}')

    def withdraw(self, money):
        if self.balance > money:
            self.balance = self.balance - money
            print(f'{money}원 출금 완료. 현재 잔액 {self.balance}')
        else:
            print('잔액부족')

user1 = Account()
user1.deposit(5000)
user1.withdraw(3000)
user1.withdraw(10000)

