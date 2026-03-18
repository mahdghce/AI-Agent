from functions.write_file import write_file

def run_tests():
    # Test 1: Overwriting an existing file
    print("Test 1 (Overwrite):")
    print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))

    # Test 2: Writing to a new subdirectory
    print("Test 2 (New Subdir):")
    print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))

    # Test 3: Security violation
    print("Test 3 (Security Check):")
    print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))

if __name__ == "__main__":
    run_tests()
