from functools import reduce
def product(a,b):
    return a*b
def main():
    data =[1,2,3,4,5,6,7,8,9]
    print("input data is:",data)
    rdata=reduce(product,data)
    print("data after reduce:",rdata)
if __name__ == "__main__":
    main()