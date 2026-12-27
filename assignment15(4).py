from functools import reduce
def addition(no1,no2):
    return no1+no2
def main():
    data = [1,2,3,4,5,6,7,8,9,10]
    print("input data is:",data)
    rdata=reduce(addition,data)
    print("data after filter :",rdata )

if __name__ == "__main__":
    main()