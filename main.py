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

