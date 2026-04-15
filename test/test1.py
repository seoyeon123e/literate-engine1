# 사용자로부터 숫자들을 입력받아 평균을 계산하는 프로그램
def calculate_average(numbers):
    total = 0
    for num in numbers:
        total = total + int(num)
    
    # 논리 오류가 숨어있을 수 있는 부분
    average = total / len(numbers) 
    return average

numbers_str = input("숫자들을 쉼표로 구분해서 입력하세요 (예: 10,20,30): ")

# 문법 혹은 런타임 오류가 발생할 수 있는 부분
numbers_list = numbers_str.split(",")

result = calculate_average(numbers_list)

print("입력한 숫자의 평균은" + str(result) + "입니다.")