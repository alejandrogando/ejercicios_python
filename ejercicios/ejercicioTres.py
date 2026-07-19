#Functions 
def addContact(my_list,name,num):
    my_list ={name : num}
    return my_list

def searchContact(name,my_list):
    if name in my_list:
      return True
     
        
        
print("===== PHONE BOOK =====")
op = -1
while op!=6: 
    print("1-Add Contact")  
    print("2-Search Contact")
    print("3-Show All Contact")
    print("4-Update Contact")
    print("5-Delete Contact")
    print("6-Exit")
    print("Enter Option:")
    op =int(input() )
    match op:
        case 1:
            print("Enter the contact name:")
            name = input()
            print("Enter the telephone number:")
            num = int(input())
            my_list = addContact(my_list,name,num)
            print(my_list)
        case 2:
            print("Enter name:")
            name = input()
            if searchContact(name,my_list) == True:
                 print(my_list[name])
            else:
                print("dont exist contact ")
                
        case 3: 
            print(my_list)
        case 4:
            print("Enter name:")
            name = input()
            if searchContact(name,my_list) == True:
                print("Enter new Number Please:")
                newNumber = int(input())
                my_list = {name : newNumber}
            else:
                print("dont exist contact ")  
            
        case 5:
            print("Enter name:")
            name = input()
            if searchContact(name,my_list) == True:
                del my_list[name]
                
                
        case 6:
            exit()
           