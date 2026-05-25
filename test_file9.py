class Library:
    def __init__(self) -> None:
        self.lib_name = "Hercules Library"

    class Book:
        def __init__(self, which_lib) -> None:
            self.which_lib = which_lib

        def library_info(self) -> str:
            return self.which_lib.lib_name
        
my_lib = Library()
book1 = my_lib.Book(my_lib)
print(book1.library_info())