"""
You are given the Electricity Meter Reading for the N months inside a list. You need to find out the Final Bill Amount for the three months.
For the first 100 kWh, the rate is ₹8 per kWh. 
For the next 200 kWh (from 101 to 300 kWh), the rate is ₹12 per kWh.
For any usage above 300 kWh, the rate is ₹15 per kWh.
For usage = 350 kWh:
First 100 kWh = 100 × ₹8 = ₹800
Next 200 kWh = 200 × ₹12 = ₹2400
Remaining 50 kWh = 50 × ₹15 = ₹750
Total Bill = ₹800 + ₹2400 + ₹750 = 3950
The program takes an array of usages, the program prints the sum
example usages = [350, 150, 100];

"""
ls=[350, 150, 100]
sum=0
for i in ls:
    if(i<=100):
        r=i*8
    elif(i>100 and i<300):
        r=(100*8)+((i-100)*12)    
    elif(i>300):
        r=(100*8)+(200*12)+((i-300)*15)
    sum+=r 
print(sum)          