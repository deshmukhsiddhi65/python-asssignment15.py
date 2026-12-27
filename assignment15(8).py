def divisible(no):
    return no%3==0 & no%5==0
def main():
    data =[15,20,25,30,35,40,45,50,60]
    print("input data is:",data)
    fdata =list(filter(divisible,data))
    print("data after filter :",fdata )

if __name__ =="__main__":
    main()