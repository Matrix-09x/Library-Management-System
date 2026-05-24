# object oriented programming 

class library_management : 
    def __init__(self):
        self.books = [
    "Atomic Habits",
    "Deep Work",
    "Harry Potter",
    "The Alchemist",
    "One Piece",
    "Rich Dad Poor Dad"
]
        self.books_details = {
     "Atomic Habits": {
        "Title": "Atomic Habits",
        "Author": "James Clear",
        "Availability_status": "Yes"}
    ,

     "Deep Work" : {
        "Title": "Deep Work",
        "Author": "Cal Newport",
        "Availability_status": "Yes"}
    ,

     "Harry Potter" : {
        "Title": "Harry Potter",
        "Author": "J.K. Rowling",
        "Availability_status": "Yes"}
    ,

      "The Alchemist" : {
        "Title": "The Alchemist",
        "Author": "Paulo Coelho",
        "Availability_status": "Yes"}
    ,

      "One Piece" : {
        "Title": "One Piece",
        "Author": "Eiichiro Oda",
        "Availability_status": "Yes" }
    ,

      "Rich Dad Poor Dad" : {
        "Title": "Rich Dad Poor Dad",
        "Author": "Robert Kiyosaki",
        "Availability_status": "Yes"
    }
}
    
    
    


class books_library(library_management) :

    def __init__(self):
        super().__init__() 
        self.Borrowed_books = []
       
    
    def show_book_detials(self,book) :
        print(self.books_details[book])

    def show_available_books(self) :
        print(self.books)


    def add_books(self,book) :
        return self.books.append(book)
    
    def remove_books(self,book) : 
        return self.books.remove(book)
    
    def borrow_book(self,book) :
        if book in self.books :
            print("Thank you for borrowing the book")
            self.remove_books(book)
            self.books_details[book]["Availability_status"] = "No" 
            self.Borrowed_books.append(book)
        else :
            print("Sorry , this book is not available currently")
        
    def return_book(self,book) :
        if book  in self.Borrowed_books : 
           print("Thank you for returning the book")
           self.add_books(book)
           self.books_details[book]["Availability_status"] = "Yes" 
           self.Borrowed_book.remove(book)

    def show_borrowed_books(self) :
        print(self.Borrowed_books)
            


library = library_management()
book_yoyo = books_library()
book_yoyo.borrow_book("One Piece")
book_yoyo.show_book_detials("One Piece")
# book_yoyo.return_book("One Piece")
# book_yoyo.show_book_detials("One Piece")

book_yoyo.show_available_books()
book_yoyo.show_borrowed_books()

# books_details = books_library()

# books_details.show_book_detials("Deep Work")


    











# books_library.add_books({"Title" :  "alchmey of souls" , "Author" : "Idk","Availaliblity_status" : "Yes"})

# books_library.remove_books({"Title" :  "Naruto" , "Author" : "kishimoto","Availaliblity_status" : "Yes"})

# print(books_library.books)





    
        