
from functions.get_file_content import get_file_content

lorem_test=get_file_content("calculator", "lorem.txt").split("[")
print(str(len(lorem_test[0]))+"["+lorem_test[1])
print(get_file_content("calculator", "main.py"))
print(get_file_content("calculator", "pkg/calculator.py"))
print(get_file_content("calculator", "/bin/cat"))
print(get_file_content("calculator", "pkg/does_not_exist.py"))