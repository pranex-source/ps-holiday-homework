"""
You are building a cart page for your website. The website sells (10 marks)
Mug - M - 500 INR Per piece
Jeans - J - 3000 INR Per piece
T shirt - T - 1500 INR Per piece
Pen - P - 10 INR Per piece

You need to calculate the total price of the cart based on the sample Input and output as items
are added on the cart
Sample Input [“M 3”, “J 1”, “T 2”]
Output
7500 INR

Explanation
Sample Input
The first line indicates the number of lines of the input
The next time indicates the items and space with price
M is Mug, J is Jeans, T is for T shirt, P is for Pen
Sample Output
3 Mugs is 1500
1 Jeans is 3000
2 Tshirt is 3000

"""
ls=["M 3","J 1", "T 2"]
sum=0
for i in ls:
    if(i==""):
        continue
    a=i.split()
    c=0
    if(a[0]=="M"):
        c=500*int(a[-1])
    elif(a[0]=="J"):
        c=3000*int(a[-1])
    elif(a[0]=="T"):
        c=1500*int(a[-1])
    else:
        c=10*int(a[-1])
    sum+=c
print(sum)                    
