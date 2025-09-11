# random 모듈을 가져와서
# randint(시작, 끝) 함수로
# 1~6 사이의 랜덤 숫자 6개를 뽑아라

from random import randint

# range는 숫자를 생성하는 객체
# randint: 범위에 있는 랜덤한 숫자를 반환 (로또 활용 가능)
for _ in range(6):
    n = randint(1,6)
    print('1~6중에 랜덤한 값:', n)


# time 모듈을 가져와서
# sleep(초) 함수로
# 2초 동안 기다린 뒤 "끝!"을 출력하세요

from time import sleep

sleep(5)
print('끝!')

# 