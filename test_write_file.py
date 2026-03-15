from functions.write_file import write_file

write_test_lorem = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
print(write_test_lorem)

write_test_morelorem = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
print(write_test_morelorem)

write_test_temp = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
print(write_test_temp)