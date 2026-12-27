from functools import reduce
def minimum(a,b):
    if a < b:
        return a
    else :
        return b
def main():
        data = [1,2,3,4,5,6,7,8,9,10]
        print("input data is:",data)
        rdata= reduce(minimum,data)
        print("data after reduce :",rdata )
if __name__ == "__main__":
    main()
        