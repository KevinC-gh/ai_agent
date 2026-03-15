from functions.get_files_info import get_files_info
import os

test_current_dir = get_files_info("calculator", ".")
print(test_current_dir)

test_pkg = get_files_info("calculator", "pkg")
print(test_pkg)

test_bin = get_files_info("calculator", "/bin")
print(test_bin)

test_prev_dir = get_files_info("calculator", "../")
print(test_prev_dir)