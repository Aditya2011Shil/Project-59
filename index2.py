def sieveoferatosthenes(num):
    prime=[True for i in range(num+1)]

    p=2
    while(p*p<=num):
        if (prime[p]==True):
            for i in range(p*p,num+1,p):
                prime[i]=False
        p+=1
    for p in range(10,num+1):
        if prime[p]:
            print(p)
num = int(input("Enter a number: "))

# আমরা 0 থেকে 99 পর্যন্ত sieve বানাচ্ছি (কারণ দুই অংকের সংখ্যা 10-99)
prime_list = sieveoferatosthenes(99)

for i in range(10, 100):       # ১০ থেকে ৯৯
    if i >= num:               # ইউজারের ইনপুটের সমান বা বড়
        if prime_list[i]:      # প্রাইম হলে
            print(i)

