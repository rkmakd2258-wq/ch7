# # 파이썬을 개발하다 자주 만나는 에러

# lis = [1,2,3]

# # 리스트에서 요소 꺼내기
# # 위 리스트의 인덱스 범위: 0~2
# lis[3]


# 파일 열기
# 존재하지 않는 파일응 ㄹ열면 에러남
# 'w' 쓰기모드는 상관없음
# f = open('a.txt', 'r')


# 나누는 값이 0이면 에러남
# print(4 / 0)

# # 위에 오류가 나면 프로그램이 중간에 종료됨
# print('프로그램이 정상적으로 종료되었습니다')

# 예외 처리: 오류가 발생해도 프로그램이 멈추지 않고 계속 실행할 수 있도록 처리하는 것

# 예외 처리 구조
# try 블록 안에서 오류가 발생하면 except 블록이 실행된다
# 오류가 발생하지 않으면 except 블록 실행 안됨
# try:
#     # 에러가 발생할 수 있는 코드
#     4 / 0
# # 실제로 발생되는 에러의 종류 as 변수
# # 에러타입이 맞지 않으면 예외처리가 안됨
# except IndexError as e:
#     print(e)
# # 확인용 코드
# print('프로그램이 정상적으로 종료되었습니다')

# 4 / 0
# 실제로 발생되는 에러를 확인 : ZeroDivisionError


# try - finally 구조
# finally는 오류와 상관없이 항상 실행됨
# f = None
# try:
#     # 에러가 발생할 수 있는 코드
#     f = open('test.txt', 'r')
# finally:
#     # 에러 발생 여부와 상관없이 항상 실행돼야 하는 코드
#     f.close()
#     print('file close')

# 오류 여러개 처리하기
# 발생하는 오류에 따라 except 블록을 찾아간다
# try:
#     lis= [1,2,3]
#     lis[3] #IndexError
#     4/0
# # except 블록 하나로 에러 여러개 처리하기
# except (IndexError, ZeroDivisionError) as e:
#     print(e)


# try-except-else 구조
# else: 오류가 발생하지 않으면 실행되는 블록

# 술집에 온 사람의 나이를 확인하고 입장 여부를 판단하는 코드
# try:
#     # 사람의 나이 입력받기
#     age = int(input()) #str->int
# except ValueError as e:
#     print('사람의 나이가 정확하지 않습니다')
# else:
#     # 에러가 발생되지 않았으면 프로그램을 이어서 작성
#     # 사람의 나이가 18살 이하면 입장불가
#     if age <= 18:
#         print('입장 불가!')
#     else:
#         print('입장 가능~')

# 잘못된 값이 들어오면 형변환 불가
# age = int(input()) #ValueError

# try-except-finally
# f를 try와 finally 모두 사용하기 위해서
# f를 전역 변수로 선언
# 전역변수란? 제일 밖에서 선언되어 모든 곳에서 사용할 수 있는 변수

f = None
try:
    f = open('test.txt', 'w')
except FileNotFoundError as e:
    print(e)
finally:
    if f == None:
        print('파일이 없습니다')
    else:
        print('파일을 닫았습니다')
        f.close()


# raise : 에러를 강제로 발생시키는 명령
# 함수 오버라이드를 강제할때 사용하는 코드
# 먼저 클래스 만들기
# class Bird:
#     def fly():
#         # 이 코드는 자식 클래스에서 함수를 사용하지 못하게 할 때 사용
#         # NotImplementedError 에러를 강제로 발생시키기
#         raise NotImplementedError


# Bird를 상속받는 자식 클래스 만들기
# class Eagle(Bird):
#     # 자식은 물려받은 함수를 쓰려면 무조건 오버라이드를 해야함
#     def fly(self):
#         print('fly~~~~')
        

# 일단 객체를 만들고 물려받은 함수 쓰기
# eagle = Eagle()
# eagle.fly()
