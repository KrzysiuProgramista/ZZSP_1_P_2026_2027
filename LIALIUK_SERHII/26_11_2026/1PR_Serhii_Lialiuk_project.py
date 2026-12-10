import sys               

records = []

Sorted_Records = []


allowed_categories = ["camera,item,weapon,money"]

record_example =[ {
    "Name":"name",
    "Categories" :"category",
    "Information":"Info",
    "Status": "status"
}]

def Adding_Record(Name_Record,Name,Categories,Information):
    Name_Record ={
        "Name_Record":Name_Record,
        "Name":Name,
        "Category":Categories,
        "Info":Information,
        "status":False
    }
    if Name_Record["status"] == False:
        Sorted_Records.append(Name_Record)
    records.append(Name_Record)

def Changing_Status(Sorted_Records,Selected_Records):
    for Selected_Records in Sorted_Records:
        if Selected_Records == Sorted_Records[Name_Record]:
            Name_Record["status"] = True
            return Name_Record,Selected_Records
        else:
            continue


while True:
    print("\n>>>>>> Menu <<<<<<")
    print("------------------")
    print("\n1. Create/Add new record")
    print("2. Display all record")
    print("3. Display records that still require action")
    print("4. Update a selected record status to True")
    print("0. Exit the Application")
    User_Input = input("\nplease press the number for proceed. press Enter after pressing the choice you want: ")
    if User_Input == "1":
        Name_Record = input("\nPlease print the name of the record: ")
        if Name_Record == "":
            print("\nIm sorry,you can't create record without a Name.")
            Name_Record = input("\nPlease print the name of the record: ")
            continue
        Name = input("\nPlease print the Name of the whoever you want in that record. It cannot be deleted: ")
        if Name == "":
            print("Please stop that. Try again.")
            Name = input("\nPlease print the Name of the whoever you want in that record. It cannot be deleted: ")
            continue
        Categories = input("\nPlease write the category of the borrowed item,or whatever. Allowed categories is: camera,item,weapon,money: ")
        if Categories == "":
            print("PLEASE STOP THIS,PRINT SOMETHING IM BEGGING YOU")
            Categories = input("\nPlease write the category of the borrowed item,or whatever. Allowed categories is: camera,item,weapon,money: ")
            continue
        if Categories.lower() != "camera":
            if Categories.lower() != "item":
                if Categories.lower() != "weapon":
                    if Categories.lower() != "money":
                        print("Im sorry,you can't print unrestricted file")
        Information = input("\nPrint any info of the record: ")
        Adding_Record(Name_Record,Name,Categories,Information)
        print("\nCreation is completed.")
    elif User_Input == "2":
        if records == {}:
            print("\nThe records are empty,im reccomending you to create one record.")
            continue
        print(records)
    elif User_Input == "3":
        if records == []:
            print("Try to create records first.")
            continue
        print(Sorted_Records)
    elif User_Input == "4":
        print("It doesn't work,my bad.(W.I.P.)")
        continue
    elif User_Input == "0":
        print("\nGoodbye!!!")
        sys.exit()

