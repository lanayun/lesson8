first = int(input("enter value:"))
sec = int(input("enter value:"))
third = int(input("enter value:"))
aver = (first+sec+third)/3
if first<aver:
    print("first number",first,("is smaller then average "),aver)
if sec<aver:
    print("second number",sec,("is smaller then average "),aver)
if third<aver:
    print("third number",third,("is smaller then average "),aver)