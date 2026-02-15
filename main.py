# num = str(input("Enter a positive integer: "))
# for i in range(len(num)):
#     armstrong = (num[0:i])**(int(len(num)))
#     i+1
#     print(armstrong)


val = str(input("Enter a number: "))
power = len(val)
sum = 0

for i in val:
    sum += int(i)**power
if sum == int(val):
    print(f"{val} is an Armstrong number.")
else:
   print(f"{val} is not an Armstrong number.")