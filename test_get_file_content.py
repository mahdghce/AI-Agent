from functions.get_file_content import get_file_content

def run_tests():
    # Test 1: Truncation Check
    print("Testing lorem.txt truncation:")
    result_lorem = get_file_content("calculator", "lorem.txt")
    print(f"Content length: {len(result_lorem)}")
    print(f"Ends with truncation message: {'truncated' in result_lorem}")

    # Test 2: Standard files
    print("main.py content:")
    print(get_file_content("calculator", "main.py"))

    print("pkg/calculator.py content:")
    print(get_file_content("calculator", "pkg/calculator.py"))

    # Test 3: Security violation
    print("Security Test (/bin/cat):")
    print(get_file_content("calculator", "/bin/cat"))

    # Test 4: Missing file
    print("Missing File Test:")
    print(get_file_content("calculator", "pkg/does_not_exist.py"))

if __name__ == "__main__":
    run_tests()