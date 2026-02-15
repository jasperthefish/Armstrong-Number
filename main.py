num = str(input("Enter a positive integer: "))
for i in range(len(num)):
    armstrong = (num[0:i])**(int(len(num)))
    i+1
    print(armstrong)