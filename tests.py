from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content 
from functions.write_file import write_file
from functions.run_python_file import run_python_file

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

    output = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    print(output)
    print()
    output = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    print(output)
    print()
    output = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    print(output)
    print()

    output = run_python_file("calculator", "main.py")
    print(output)
    print()
    output = run_python_file("calculator", "main.py", ["3 + 5"]) 
    print(output)
    print()
    output = run_python_file("calculator", "tests.py")
    print(output)
    print()
    output = run_python_file("calculator", "../main.py") 
    print(output)
    print()
    output = run_python_file("calculator", "nonexistent.py") 
    print(output)
    print()

if __name__ == "__main__":
    test()