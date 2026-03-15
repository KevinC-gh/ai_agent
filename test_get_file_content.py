from functions.get_file_content import get_file_content

test_lorem = (get_file_content("calculator", "lorem.txt"))
print(test_lorem)

test_main = get_file_content("calculator", "main.py")
print(test_main)

test_pkg_calc = get_file_content("calculator", "pkg/calculator.py")
print(test_pkg_calc)

test_bin = get_file_content("calculator", "/bin/cat")
print(test_bin)

test_pkg_dne = get_file_content("calculator", "pkg/does_not_exist.py")
print(test_pkg_dne)