from circle import MATH
from is_even import even
from is_prime import prime
from temperature import Temperature_translation

def main(): #Функция
    MATH(int(input('Введите длину радиуса в сантиметрах: ')))
    prime(int(input('Введите число: ')))
    Temperature_translation(int(input('Введите число в градусах Цельсия: ')))
    even(int(input('Введите число для проверки: ')))

if __name__ == '__main__':
    main()

