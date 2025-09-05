import os
import zipfile

# Create sample data directory and files
os.makedirs("data", exist_ok=True)

books_csv = """ISBN,Title,Author,CopiesTotal,CopiesAvailable
9780132350884,Clean Code,Robert C. Martin,5,4
9780262033848,Introduction to Algorithms,Cormen et al.,3,3
9780131103627,The C Programming Language,Kernighan & Ritchie,4,4
"""

members_csv = """MemberID,Name,PasswordHash,Email,JoinDate
1001,Alice Smith,$2b$12$Qk3F1XtTevYdHbP6fF4G6uKo4ZrV0T5TR1fH7AVsnY5VYwvjzJ7zy,alice@example.com,2025-09-05
1002,Bob Johnson,$2b$12$YB79Y1FVOFAnhfvsIhiMZ.wQmAtksV7ZAp/UgK0reWTfDTSR9TzJ6,bob@example.com,2025-09-05
"""

loans_csv = """LoanID,MemberID,ISBN,IssueDate,DueDate,ReturnDate
1,1001,9780132350884,2025-08-16,2025-08-30,
"""

with open("data/books.csv", "w", encoding="utf-8") as f:
    f.write(books_csv)
with open("data/members.csv", "w", encoding="utf-8") as f:
    f.write(members_csv)
with open("data/loans.csv", "w", encoding="utf-8") as f:
    f.write(loans_csv)

# Zip the files
zip_filename = "library_data.zip"
with zipfile.ZipFile(zip_filename, 'w') as zipf:
    zipf.write("data/books.csv")
    zipf.write("data/members.csv")
    zipf.write("data/loans.csv")

zip_filename
