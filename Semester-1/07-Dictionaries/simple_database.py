# A small course catalog: course code -> course title
courses = {
    "CSCI-UA.0002": "Introduction to Computer Programming",
    "CSCI-UA.0101": "Introduction to Computer Science",
    "CSCI-UA.0102": "Data Structures",
    "CSCI-UA.0201": "Computer Systems Organization",
}

while True:
    user_course = input("Enter a course code (or done): ").upper()
    if user_course == "DONE":
        print(f"The catalog has {len(courses)} courses.")
        break
    if user_course in courses:
        print(f"{user_course}: {courses[user_course]}")
    else:
        print(f"{user_course} is not in the catalog.")
        new_user_course = input("Enter a title to add it (or press Enter to skip): ")
        if len(new_user_course) == 0:
            pass
        else:
            courses[user_course] = new_user_course
            print(f"Added {user_course}: {courses[user_course]}")
