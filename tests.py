from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content


def test():
    # result = get_files_info("calculator", ".")
    # print("Result for current directory:")
    # print(result)
    # print("")

    # result = get_files_info("calculator", "pkg")
    # print("Result for 'pkg' directory:")
    # print(result)

    # result = get_files_info("calculator", "/bin")
    # print("Result for '/bin' directory:")
    # print(result)

    # result = get_files_info("calculator", "../")
    # print("Result for '../' directory:")
    # print(result)
    
    res = get_file_content("calculator", "main.py")
    print(res)
    res = get_file_content("calculator", "pkg/calculator.py")
    print(res)
    res = get_file_content("calculator", "/bin/cat")
    print(res)
    res = get_file_content("calculator", "pkg/does_not_exist.py")
    print(res)

if __name__ == "__main__":
    test()
