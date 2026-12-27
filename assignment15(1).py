def square(no):
    return no*no


def main():
    data=[2,3,4,5,6]
    print("input data:",data)
    mdata=list(map(square,data))
    print("data after map: ",mdata)

if __name__ == "__main__":
    main()