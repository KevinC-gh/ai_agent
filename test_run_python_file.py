from functions.run_python_file import run_python_file

calc_main_test = run_python_file("calculator", "main.py")
print(calc_main_test)

three_plus_five_test = run_python_file("calculator", "main.py", ["3 + 5"])
print(three_plus_five_test)

calc_tests_test = run_python_file("calculator", "tests.py")
print(calc_tests_test)

calc_up_main_test = run_python_file("calculator", "../main.py")
print(calc_up_main_test)

calc_ne_test = run_python_file("calculator", "nonexistent.py")
print(calc_ne_test)

calc_lorem_test = run_python_file("calculator", "lorem.txt")
print(calc_lorem_test)


