# 자동차 클래스
# 속성 : 모델명, 색상

# 자동차 객체를 2대 만들고 정보를 출력하세요
# 실행 결과)
# 소나타 흰색
# 아반떼 검정색

class Car:
    # 함수의 매개변수
    # 함수 작업을 위해 잠깐 사용하는 값
    # 함수의 매개변수와 클래스의 멤버변수는 이름이 같아도 될까? -> ㅇㅇ됨. 파이썬이 알아서 구분해줌                                                                                                                                                               
    def __init__(self, model, color):
        # 멤버변수 = 새로운 값
        # 객체가 계속 가지고 있는 값
        # 멤버변수는 계속 사용!
        self.car_model = model #멤버변수=매개변수
        self.car_color = color
    
    def info(self):
        print(self.car_model, self.car_color)

car1 = Car('소나타', '흰색')
car1.info()

car2 = Car('아반떼', '검정')
car2.info()




# Order 클래스를 만들어주세요
# 속성:주무번호, 상품명, 수량
# 기능: 주문번호와 삼품명 출력
# Order 클래스로 객체를 2개 만들고 출력하세요
# 실행경과)
# 101 노트북 3
# 102 마우스 5

class Order:
    def __init__(self, order_id, product, quantity):
        self.order_id = order_id
        self.product = product
        self.quantity = quantity

    def info(self):
        print(self.order_id, self.product, self.quantity)

o1 = Order(101, '노트북', 3)
o1.info()

o2 = Order(120, '마우스', 5)
o2.info()

print(o1.product)





