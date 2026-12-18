def main():
    r=int(input("enter the resistor value:"))
    v=int(input("enter the voltage value:"))
    current(r,v)

def current(r,v):
    i=v/r
    print("current I:",i)
    power(i,v)

def power(i,v):
    p=v*i
    print("power:",p)

main()