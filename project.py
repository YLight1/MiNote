import os
from datetime import datetime

file_path=None
def main():
    if not os.path.exists("final_project"):
        os.makedirs("final_project")

    print("/////////////////////////////////////////////////////////////////////////////")
    print("///                              MiNote                                   ///")
    print("/////////////////////////////////////////////////////////////////////////////")

    while True:
        users_thought=input("What's on your mind? ").lower().strip()
        if users_thought=="add note":
            add_note()
        elif users_thought=="edit note":
            edit_note()
        elif users_thought=="todo list":
            todo_list()
        elif users_thought=="show todo list":
            show_todo()
        elif users_thought=="search":
            search_somthing()
        elif users_thought=="exit":
            break

#For adding notes
def add_note(file_path=None):
    note=input("Enter note:")
    note_time=datetime.now().strftime("%Y-%m-%d %H:%M:%S") #this format is for saving the time in: year-month-day hour:minute:second format
    note_name=input("What's the name of the note file you want to save:")
    if file_path is None:
        file_path=f"final_project/{note_name}"
    with open(file_path,"a",encoding="utf-8") as file: #utf-8 is for supporting any language
        file.write(f"[{note}] [{note_time}] \n")
    print("Note has been added successfully!")


#for editing/deleting/showing notes
def edit_note(file_path=None):
    searched_file=input("Name of the file:").strip()
    file_path=f"final_project/{searched_file}" # making a path for the file automaticlly ,will make the ability for searching for the files
    if not os.path.exists(file_path): # searching the note's file
        print("Error: file not found")
        return

    with open(file_path,"r",encoding="utf-8") as file: # opening the file so we can print its contents
        notes_content=file.read() # the content is only available for reading here,the future code lines will have the ability for editing
        print("\n------------- current content -------------")
        print(notes_content)


    print("Options:")
    print("1. Replace entire content")
    print("2. Delete note")
    print("3. Append new text")
    action=input("Choose a number to do its action: ")

    if action=="1":
        new_content=input("Enter the new note: ")
        with open (file_path,"w",encoding="utf-8") as file:
            file.write(new_content)
        print("Completed!")

    elif action=="2":
        os.remove(file_path)# deleting
        print("Completed!")

    elif action=="3":
        added_text=input("Enter text to add: ")
        with open(file_path,"a",encoding="utf-8") as file:
            file.write(f"\n{added_text}")
        print("Completed!")
    else:
        print("Invalid,action denied")

#crating an activities list
def todo_list(file_path=None):
    task_list=[]
    task_number=1
    note_time=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    while True:
        task=input(f"{task_number}.")
        if task=="done":
            break
        else:
            task_number+=1
            task_list.append(task) # adding every new task

    list_name=input("What's the name of the list file you want to save:")
    if file_path is None:
        file_path=f"final_project/{list_name}"

    with open (file_path,"w",encoding="utf-8") as file: # saving the file of the todo list in a certain path
        for task in task_list:
            file.write(f"{task}\n") # saving every task in a new line
        file.write(f"Created at [{note_time}]\n\n") # saving the time that the list was added in
        print(f"List was saved in:{list_name}")
    return task_list # returning the value of the list so we can use it in a later function


#showing an already written list
def show_todo():
    search_todo=input("What's the name of the list?")
    file_path = f"final_project/{search_todo}" # necessary we know the path of the file so we can search about it
    if os.path.exists(file_path):
        with open(file_path,"r",encoding="utf-8") as file: #searching for the list to edit it
            new_todo=file.readlines()
            for line in new_todo:
                print(line.strip()) # printing every line (task)
    else:
        print("No list was found!")


def search_somthing():
        search_file=input("What's the name of the file?: ")# the note indeed will be in a file, so search if the file exists first
        file_path=f"final_project/{search_file}"
        if  os.path.exists(file_path):
             with open(file_path,"r+") as file:
                word=input("What do you wish to search?")
                for line in file: # for every line in that file:
                     if word in line: # if the word exists in that line:
                        print(line.strip()) # printing every line has the word the users want after searching for it in the file
        else:
            print("Note does not exist")


if __name__=="__main__":
    main()
