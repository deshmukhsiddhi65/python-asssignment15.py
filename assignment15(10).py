def counteven(no):
    return  no %2==0
    
def main():
    data=[1,2,3,4,5,6,7,8,9,10]
    print("input data is :",data)
    fdata =list(filter(counteven,data))
    count =len(fdata)
    print("data after filter:",fdata)
    print("count of even data:",count)

if __name__=="__main__":
    main()