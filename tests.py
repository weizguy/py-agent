from functions.run_python import run_python_file

def run_tests():
    tests = [
        ("calculator", "main.py", []),
        ("calculator", "main.py", ["3 + 5"]),
        ("calculator", "tests.py", []),
        ("calculator", "../main.py", []),
        ("calculator", "nonexistent.py", [])
    ]

    for working_dir, test_file, args in tests:
        print(f"run_python_file(\"{working_dir}\", \"{test_file}\", {args}):")
        result = run_python_file(working_dir, test_file, args)
        print(result)
        print("\n" + "-"*50 + "\n")

if __name__ == "__main__":
    run_tests()