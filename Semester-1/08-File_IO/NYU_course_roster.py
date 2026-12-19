'''For this program there are two extra files:
  class_data.txt :
    CS0002,Introduction to Computer Programming
    CS0004,Introduction to Web Design and Computer Principles
    CS0060,Database Design and Implementation
    CS0061,Web Development
    CS0101,Introduction to Computer Science
    CS0102,Data Structures
    CS0201,Computer Systems Organization
    CS0380,Special Topics in Computer Science
  enrollment_data.txt : 
    CS0002,Hiner,Judith
    CS0002,Mcmahon,Ludivina
    CS0002,Trusty,Beatrice
    CS0002,Brinn,Jacqulyn
    CS0002,Hintzen,Floria
    CS0002,Amyx,Randolph
    CS0004,Woodman,Tilda
    CS0004,Schneiderman,Saran
    CS0004,Conn,Glayds
    CS0004,Cales,Edgar
    CS0004,Hiner,Judith
    CS0004,Lukens,Refugio
    CS0004,Alfrey,Jerrica
    CS0060,Catalfamo,Leonia
    CS0060,Brace,Celia
    CS0060,Lebrun,Lindsay
    CS0060,Vince,Randi
    CS0060,Brewster,Andre
    CS0060,Fuson,Aileen
    CS0060,Sgro,Adrianna
    CS0060,Hillock,Junko
    CS0060,Preusser,Rebecka
    CS0060,Brinkmann,Larisa
    CS0061,Eiler,Lizabeth
    CS0061,Preusser,Rebecka
    CS0061,Schneiderman,Saran
    CS0061,Pound,Britni
    CS0061,Rodman,Sherron
    CS0101,Sepe,Alta
    CS0101,Cales,Edgar
    CS0101,Schneiderman,Saran
    CS0101,Catalfamo,Leonia
    CS0101,Alfrey,Jerrica
    CS0101,Lukens,Refugio
    CS0102,Pound,Britni
    CS0102,Brinkmann,Larisa
    CS0102,Cales,Edgar
    CS0102,Conn,Glayds
    CS0102,Mcmahon,Ludivina
    CS0102,Sepe,Alta
    CS0102,Vince,Randi
    CS0102,Mccaleb,Kip
    CS0380,Mccaleb,Kip
    CS0380,Fuson,Aileen
    CS0380,Mcmahon,Ludivina
    CS0380,Schmit,Elidia
    CS0380,Tenenbaum,Christina
    CS0380,Brinn,Jacqulyn
    CS0380,Difilippo,Beulah'''
# BEGIN
# PROMPT the user a course id
user_course = input("Enter a course: ")

# TRY to
    # OPEN external file class_data.txt
# EXCEPT if
    # DISPLAY that it doesn't exist to the user
# ELSE do
try:
    connection = open("class_data.txt", "r")
except:
    print("File cannot be found")
else:
    imported_data1 = connection.read().split("\n")
    connection.close()

    # TRY to
        # OPEN external file class_data.txt
    # EXCEPT if
        # DISPLAY that it doesn't exist to the user
    # ELSE do
    try:                
        connection = open("enrollment_data.txt", "r")
    except:
        print("File cannot be found")
    else:
        imported_data2 = connection.read().split("\n")
        connection.close()
        # DISPLAY the name of the course
        # TRY to
            # OPEN external file enrollment_data.txt
        # EXCEPT if
            # DISPLAY that it doesn't exist to the user
        # ELSE do
            # DISPLAY the number of students in the given course
            # DISPLAY the name of each student
        # PART 1: The course
        id_list = []
        name_list = []
        for item in imported_data1:
            items = item.split(",")
            id_list.append(items[0])
            name_list.append(items[1])
        if user_course not in id_list:
            print("That course is not running this semester")
        else:
            index_course = id_list.index(user_course)
            print(f"The title of this course is: {name_list[index_course]}") ##
            # PART 2: The roster
            id_list2 = []
            firstname_list = []
            surname_list = []
            for item in imported_data2:
                items = item.split(",")
                id_list2.append(items[0])
                surname_list.append(items[1])
                firstname_list.append(items[2])
            total_students = 0
            name_list = []
            index = 0
            for i in id_list2:
                if i == user_course:
                    name_list.append(f"* {surname_list[index]}, {firstname_list[index]}")
                    total_students += 1
                index += 1
            print(f"There are {total_students} students enrolled in this course")
            for student in sorted(name_list):
                print(student)
# END
