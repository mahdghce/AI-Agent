from functions.get_files_info import get_files_info

def run_tests():
    # Test 1: Current Directory
    print("Result for current directory:")
    print(get_files_info("calculator", "."))

    # Test 2: Subdirectory
    print("Result for 'pkg' directory:")
    print(get_files_info("calculator", "pkg"))

    # Test 3: Outside Directory (Absolute)
    print("Result for '/bin' directory:")
    print(get_files_info("calculator", "/bin"))

    # Test 4: Outside Directory (Traversal)
    print("Result for '../' directory:")
    print(get_files_info("calculator", "../"))

if __name__ == "__main__":
    run_tests()