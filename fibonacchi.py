
n = int(input("Enter the number of terms: "))


if n <= 0:
    print("Please enter a number greater than 0.")  
elif n == 1:
    print("Fibonacci series: [0]") 
else:
   
    a, b = 0, 1
    print("Fibonacci series:", a, b, end=" ")

    for _ in range(2, n):
        c = a + b
        print(c, end=" ")
        a, b = b, c
