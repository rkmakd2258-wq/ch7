# math 모듈 가져오기
# math란? 파이썬에서 제공하는 기능 중 하나로
# 수학 함수를 갖고 ㅇ있음(abs, sum 등)
import math

# 모듈의 ceil과 floor 함수 사용하기
# ceil : 올림
# floor : 내림

print(math.ceil(3.14))
print(math.floor(3.14))


# 모듈에서 함수만 가져오기
from math import ceil, floor

# 함수 이름 그대로 사용 가능
ceil(3.14)
floor(3.14)