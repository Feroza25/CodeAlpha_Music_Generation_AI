import os
import numpy as np
import pickle
import random
from music21 import note, stream, chord
from tensorflow.keras.models import load_model

# ---------- PATH SETUP ----------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
OUTPUT_DIR = os.path.join(BASE_DIR, "generated_music")

NOTES_PATH = os.path.join(DATA_DIR, "notes.pkl")
MODEL_PATH = os.path.join(BASE_DIR, "music_model.h5")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "generated_output.mid")

os.makedirs(OUTPUT_DIR, exist_ok=True)
# --------------------------------

SEQUENCE_LENGTH = 50
GENERATE_LENGTH = 100  # number of notes to generate

# Load notes
with open(NOTES_PATH, "rb") as f:
    notes = pickle.load(f)

unique_notes = sorted(set(notes))
note_to_int = {note: num for num, note in enumerate(unique_notes)}
int_to_note = {num: note for note, num in note_to_int.items()}

# Load model
model = load_model(MODEL_PATH)

# Pick a random seed sequence
start = random.randint(0, len(notes) - SEQUENCE_LENGTH - 1)
pattern = [note_to_int[n] for n in notes[start:start + SEQUENCE_LENGTH]]

generated_notes = []

# Generate notes
for _ in range(GENERATE_LENGTH):
    prediction_input = np.reshape(pattern, (1, SEQUENCE_LENGTH, 1)).astype(np.float32)
    prediction_input /= float(len(unique_notes))

    prediction = model.predict(prediction_input, verbose=0)
    index = np.argmax(prediction)
    result = int_to_note[index]

    generated_notes.append(result)

    pattern.append(index)
    pattern = pattern[1:]

# Convert generated notes to MIDI (bulletproof fix)
output_notes = []

for pattern in generated_notes:
    if '.' in str(pattern):
        # It's a chord
        notes_in_chord = []
        for n in pattern.split('.'):
            new_note = note.Note()
            new_note.pitch.midi = int(n)
            notes_in_chord.append(new_note)
        output_notes.append(chord.Chord(notes_in_chord))
    else:
        # It's a single note
        new_note = note.Note()
        new_note.pitch.midi = int(pattern)
        output_notes.append(new_note)

# Write to MIDI file
midi_stream = stream.Stream(output_notes)
midi_stream.write("midi", OUTPUT_PATH)

print("🎶 Music generated successfully!")
print(f"📁 Saved to: {OUTPUT_PATH}")
