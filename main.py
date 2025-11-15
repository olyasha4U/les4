# import logging
# a = 123
# b = 321
#
# logging.basicConfig(level=logging.INFO, filename="logs.log", filemode="w", format="Hello :%(asctime)s:%(levelname)s - %(message)s")
# logging.info(b)
# logging.info("Hello")

#перший метод
#assert 2+2==5 # False True



# """
# >>> 2+2 #вираз
# 5 # шо ми очікуємо
# """
# if __name__ == "__main__":
#     import doctest
#     doctest.testmod()
import unittest
#
from main import *
# def f1 (a,b):
#     if b<0:
#         return a+b
#     else :
#         return a-b
#
# class MeTEst(unittest.TestCase):
#
#     def test_negative(self):
#         for i in range(5):
#             self.assertEqual(f1(i, 3),i*3)
#
#     def test_zero(self):
#         for i in range(5):
#             self.assertEqual(f1(-3, -2),6)
#
#     def test_positive (self):
#         for i in range(5):
#             self.assertEqual(f1(1, 8),1*8)
#
# if __name__ == "__main__":
#     unittest.main()

def f2(b):
    if b == "Світло ввімкунуте":
        return True
    elif b == "Світло вимкнуте ":
        return False
class Test(unittest.TestCase):
    def test1(self):
        for i in range(3):
            self.assertEquals(f2("Світло ввімкнуте"), True)
    def test2 (self):
        for i in range(3):
            self.assertEquals(f2("Світло вимкнуте"), False)
    def test3(self):
        for i in range(3):
            self.assertEquals(f2("світло ввімкнуте"), True)
    def test4(self):
        for i in range(3):
            self.assertEquals(f2("світло вимкнуте"), False)
    def test5(self):
        for i in range(3):
            self.assertEquals(f2("cdsnkj dbvryent"), False)
    def test6(self):
        for i in range(3):
            self.assertEquals(f2("cdsnkj ddsvryent"), True)

if __name__ == "__main__":
     unittest.main()


