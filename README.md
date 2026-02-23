# Musical Instruments Inventory

📌 Overview
This is a simple Python Object-Oriented Programming (OOP) project that demonstrates how to create a class, define attributes and methods, and create multiple objects.

The program models different musical instruments and allows them to:

“Play” (print a fun message)

Show a basic fact about the instrument

🧠 Concepts Used

Python Classes and Objects

__init__ constructor

Instance attributes

Instance methods

Creating multiple objects from a class

🏗️ Class Structure
Class: MusicalInstrument
Attributes
Attribute	Description
name	Name of the instrument
instrument_type	Category (Woodwind, Brass, String, etc.)
Methods
Method	Description
play()	Prints a message that the instrument is fun to play
get_fact()	Returns a string describing the instrument type
💻 Code Example
class MusicalInstrument:
    def __init__(self, name, instrument_type):
        self.name = name
        self.instrument_type = instrument_type

    def play(self):
        print(f"The {self.name} is fun to play!")  

    def get_fact(self):
        return f"The {self.name} is type of {self.instrument_type}."      


instrument_1 = MusicalInstrument("Oboe", "Woodwind")
instrument_2 = MusicalInstrument("Trumpet", "Brass")
instrument_3 = MusicalInstrument("Guitar", "String")

instrument_1.play()
print(instrument_1.get_fact())
instrument_2.play()
print(instrument_2.get_fact())
instrument_3.play()
print(instrument_3.get_fact())
▶️ How to Run

Make sure you have Python installed (Python 3.x recommended)

Save the file as:

musical_instrument.py

Run the program:

python musical_instrument.py
📌 Expected Output
The Oboe is fun to play!
The Oboe is type of Woodwind.
The Trumpet is fun to play!
The Trumpet is type of Brass.
The Guitar is fun to play!
The Guitar is type of String.
📚 Learning Outcome

By completing this project, you will learn:

How to design a basic class in Python

How to create and use objects

How to organize code using OOP principles

🚀 Future Improvements

You can enhance this project by:

Adding more instruments

Adding a play_sound() method

Taking user input for instrument details

Using inheritance (e.g., StringInstrument, BrassInstrument)

👨‍💻 Author
Abhishek Borade
