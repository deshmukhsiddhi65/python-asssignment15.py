from functools import reduce
def maximum(a,b):
    if a > b:
        return a
    elif b > a:
         return b
    else :
        return 
def main():
        data = [12,76,45,90,36,86,43,10,67]
        print("input data is:",data)
        rdata= reduce(maximum,data)
        print("data after reduce :",rdata )
if __name__ == "__main__":
    main()
        