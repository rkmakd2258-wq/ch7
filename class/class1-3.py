


# 카페에서 커피를 주문하는 프로그램 작성하기

# 커피 클래스 만들기
# 속성 : 커피명 (예:아메리카노, 라떼)
# 커피를 주문하는 로직 추가
# 커피를 주문하면 주문건수가 올라감
# 속성: 커피명, 누적주문건수
class Coffee:
    # 생성자: 객체 생성+데이터 초기화
    def __init__(self, name):
        self.coffee_name = name #멤버변수 = 새로운 값
        self.cnt = 0
    # 커피를 주문하는 함수
    # 매개변수: 주문수량
    def order(self, num):
        # 누적건수 계산하기
        self.cnt = self.cnt + num
        print(f'{self.coffee_name}를 {num}잔 추가 주문했습니다')
        print(f'총 {self.cnt}잔')

# Coffee 클래스로 아메리카노와 라떼 생성
c1 = Coffee('아메리카노')
c2 = Coffee('라떼')

# 커피 주문하기
# 아메리카노 주문!
c1.order(2)
c1.order(3)

c2.order(1)
c2.order(2)