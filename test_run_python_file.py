from functions.run_python_file import run_python_file

def run_tests():
    # Test 1: Run main.py (No args)
    print("Test 1: Run main.py")
    print(run_python_file("calculator", "main.py"))

    # Test 2: Run main.py with addition
    print("Test 2: Run main.py with '3 + 5'")
    print(run_python_file("calculator", "main.py", ["3 + 5"]))

    # Test 3: Run existing tests
    print("Test 3: Run tests.py")
    print(run_python_file("calculator", "tests.py"))

    # Test 4: Security Violation (Traversal)
    print("Test 4: Out of bounds check")
    print(run_python_file("calculator", "../main.py"))

    # Test 5: Missing File
    print("Test 5: Non-existent file")
    print(run_python_file("calculator", "nonexistent.py"))

    # Test 6: Wrong File Type
    print("Test 6: Not a Python file")
    print(run_python_file("calculator", "lorem.txt"))

if __name__ == "__main__":
    run_tests()