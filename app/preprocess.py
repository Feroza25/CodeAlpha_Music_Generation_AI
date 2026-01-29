import os
import pickle
from music21 import converter, instrument, note, chord

# ---------- PATH SETUP ----------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
MIDI_DIR = os.path.join(DATA_DIR, "midi_files")
NOTES_PATH = os.path.join(DATA_DIR, "notes.pkl")
# --------------------------------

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

for file in os.listdir(MIDI_DIR):
    if file.endswith(".mid"):
        file_path = os.path.join(MIDI_DIR, file)
        all_notes.extend(extract_notes(file_path))

with open(NOTES_PATH, "wb") as f:
    pickle.dump(all_notes, f)

print("✅ Notes extracted and saved to data/notes.pkl")
