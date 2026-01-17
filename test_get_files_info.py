from functions.get_files_info import get_files_info
def print_directory(directory):
    print(f"Results from the {"current" if directory=="." else "'"+directory+"'"} directory:")
    print(get_files_info("calculator", directory))

print_directory(".")
print_directory("pkg")
print_directory("/bin")
print_directory("../")