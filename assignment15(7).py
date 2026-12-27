def string(x):
    return len(x) > 5
def main ():
    data = ["banana","apple","orange","grapes","seed"]
    print("input data is:",data)
    fdata =list(filter(string,data))
    print("data after filter :",fdata )

if __name__ == "__main__":
    main()