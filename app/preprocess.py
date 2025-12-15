import os
import pickle
from music21 import converter, instrument, note, chord

def extract_notes(midi_path):
    notes = []

    midi = converter.parse(midi_path)
    parts = instrument.partitionByInstrument(midi)

    if parts:
        notes_to_parse = parts.parts[0].recurse()
    else:
        notes_to_parse = midi.flat.notes

    for element in notes_to_parse:
        if isinstance(element, note.Note):
            notes.append(str(element.pitch))
        elif isinstance(element, chord.Chord):
            notes.append('.'.join(str(n) for n in element.normalOrder))

    return notes


all_notes = []

for file in os.listdir("data/midi_files"):
    if file.endswith(".mid"):
        file_path = f"data/midi_files/{file}"
        all_notes.extend(extract_notes(file_path))

with open("data/notes.pkl", "wb") as f:
    pickle.dump(all_notes, f)

print("✅ Notes extracted and saved")
