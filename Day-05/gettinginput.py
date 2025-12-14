import sys
import os
print(os.getenv("Nandeesh"))
def add(num1,num2):
  total=num1+num2
  return total

num1=int(sys.argv[1])
num2=int(sys.argv[2])
print(add(num1,num2))

