name = "ihatethisplace"
my_var = {}

def count_char(name, my_var):
    for i in name:
        if i not in my_var:
            my_var[i] = 1
        else:
            my_var[i] += 1 
    return my_var

# print(count_char(name, my_var))

li = {}

def fib(n, li):
    if n == 0 or n == 1:
        return n
    
    if n in li:
        return li[n]
    
    li[n] = fib(n-1, li) + fib(n-2, li)
    print(li)
    return li[n]

print(fib(8, li))