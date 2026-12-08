
#given data
books = {
    "B101": ["Python Basics", "Ali Khan", "Programming", 5],
    "B102": ["Networking Essentials", "Sara Ahmed", "Networking", 3],
    "B103": ["Database Design", "Ali Khan", "Databases", 2],
    "B104": ["Introduction to AI", "Hina Malik", "AI", 4],
    "B105": ["Cyber Security Guide", "Sara Ahmed", "Security", 0],
}
members = ["Hamza", "Ayesha", "Zainab", "Bilal"]
categories = ("Programming", "Networking", "Databases", "AI", "Security")
ayesha_read = {"Programming", "AI", "Networking"}
bilal_read = {"AI", "Security", "Programming"}
#part 1 string
name = input("Enter Librarian's name:  ")
name = name.strip()
name = name.title()
print(f"Librarian name is {name} ")
print("*"*40)
print("Welcome to Libirary Management System")
print("*"*40)
book = input("Enter a Book name:  ")
book = book.title()
print(f"Clean Title is : {book}" )
length = len(book)
print(f"Lenght is {length}")
book =book.lower()
counter = 0

for ch in book :
    if ch in "aeiou" :
        counter+=1
        
print("Total vowels are : ", counter)
code = book[:3]
code = code.upper()
print("Code for the Book is :", code,length)

#PART 2
name_add = input("Enter member to add : ")
if name_add in members :
    print ("User Already Exist")
else:
    members.append(name_add)
members.sort()
for i in range(0, len(members)) :
    print(i ,members[i] )
print(members[:2])
print("Total Number of Students are", len(members))
members.remove("Bilal")
print(members)
#part 3
for i in range (0,4):
    print ("Avaliable catagores are :",categories[i])
print("Number of catagories are", len(categories))
record = ("B101", "Python Basics", 5)
for i in range (0,3):
   print(i,record[i])
   
''''Tuuple is a good Choice for Catagories because its size can't be changed later
categories[0] = "Math this commad wil result as a compilor error'''
#part 4 sets
a = ayesha_read & bilal_read
print("Bokks read by both :",sorted(a))
a= ayesha_read | bilal_read
print("read by either ", sorted(a))
a = ayesha_read - bilal_read
print("Only by Ayesha",sorted(a))
authors = set()
for ch in books.values():
    authors.add(ch[1])
new = sorted(authors)
print(authors)
print("Original Lenght",len(authors))
authors.add("ali")
print("Lenght after",len(authors))

#PART 5
print("Eneter 1 to View all books")
print("Eneter 2 to Search")
print("Eneter 3 to Add a book")
print("Eneter 4 to Borrow")
print("Eneter 5 to Return")
a = int(input())

match a:
    case 1:
        for i in books.items():
            print(i)
        




