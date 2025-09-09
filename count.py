import time

x=int(input("Enter a time in seconds : "))
for z in range(x,-1,-1):
    seconds=z%60
    time.sleep(0.2)
    minutes=int(z/60)
    time.sleep(0.2)
    hours=int(z/3600)
    time.sleep(0.2)
    print(f"{hours:02}:{minutes:02}:{seconds:02}")
time.sleep(2)
print("Time is up !")