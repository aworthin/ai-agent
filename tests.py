from functions.get_files_info import get_files_info

def test():
    print("Result for current directory:")
    output = get_files_info("calculator", ".")
    print(output)
    print()

    print("Result for 'pkg' directory:")
    output = get_files_info("calculator", "pkg")
    print(output)
    print()

    print("Result for '/bin' directory:")
    output = get_files_info("calculator", "/bin")
    print(output)
    print()

    print("Result for '../' directory:")
    output = get_files_info("calculator", "../")
    print(output)
    print()

    #print("Result for tests.py file:")
    #output = get_files_info("calculator", "tests.py")
    #print(output)
    #print()

if __name__ == "__main__":
    test()