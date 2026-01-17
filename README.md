# MyNote
#### Video Demo:<https://youtu.be/MfLUKuyHH7A>
#### Description:
MiNote is a simple yet functional command-line program that allows users to write their own notes,edit them, and create structured “Activities Lists” (to-do lists) that can help inspire productivity and goal achievement.The application is designed to make note-taking quick and easy through a clear and minimal interface that runs entirely in the terminal.
The purpose of this project is to build a fully functional,user-friendly note-taking application that works completely from the command line, without the need for any graphical interface or external tools. It was created as part of the final project requirement for CS50P (Introduction to Programming with Python), and it showcases how much can be done using only Python’s built-in features.The application is built using Python’s standard library only, except for one external library used solely for testing purposes.All data is stored persistently in plain text files.

**MiNote allows users to**:
Add personal notes with timestamps.
Create to-do lists with numbered items.
Edit existing notes.
View stored notes and tasks.
Search through the saved content using keywords.

The program runs in a continuous loop until the user decides to exit, which creates a smooth and interactive experience. Every action the user performs is followed by clear instructions and feedback. This makes the program easy to use even for those who are new to programming or using command-line interfaces.

*When the user starts the program, it greets them with a simple interface and instructions*
**The following commands are available**:
Type add note to enter a new personal note.
Type edit note to modify an existing note entry.
Type todo list to create a custom numbered to-do list.
Type show todo list to view your current tasks.
Type search to look for specific words or entries in the saved files.
Type exit to close the application safely.
All files are automatically saved inside a folder named `final_project`. If this folder does not already exist,the program will create it when it first runs. Notes are saved with the current date and time, while to-do lists are saved in a clean, numbered format for easy tracking

A separate file called `test_project.py` contains a set of unit tests written using the `pytest` and `unittest` libraries. Before running the tests, the user must install `pytest` using the command `pip install pytest`. Once installed, tests can be executed with:
`pytest test_project.py`

This project uses only the standard Python libraries:
`datetime` used to store the exact time and date of notes and tasks.
`os` used for file and folder management.
`unittest` and `pytest` used to test the project’s features.
`sys` used to append the project directory to Python’s search path (sys.path), allowing files like `main.py` to be imported easily during testing.



**Author**
name: Ahmad Osama Omar Alsawalhi, a Software Engineering student.
country: Jordan
