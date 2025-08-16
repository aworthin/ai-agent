from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content 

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

    #output = get_file_content("calculator", "lorem.txt")
    #print(output)
    #print()

    output = get_file_content("calculator", "main.py")
    print(output)
    print()

    output = get_file_content("calculator", "pkg/calculator.py")
    print(output)
    print()
    
    output = get_file_content("calculator", "/bin/cat") 
    print(output)
    print()
    
    output = get_file_content("calculator", "pkg/does_not_exist.py")
    print(output)
    print()

if __name__ == "__main__":
    test()