import numpy as np
import pickle
from music21 import instrument, note, stream, chord
from tensorflow.keras.models import load_model
import random

SEQUENCE_LENGTH = 50

# Load notes
with open("data/notes.pkl", "rb") as f:
    notes = pickle.load(f)

unique_notes = sorted(set(notes))
note_to_int = {note_: num for num, note_ in enumerate(unique_notes)}
int_to_note = {num: note_ for note_, num in note_to_int.items()}

# Load trained model
model = load_model("music_model.h5")

# Random seed
start = random.randint(0, len(notes) - SEQUENCE_LENGTH - 1)
pattern = [note_to_int[n] for n in notes[start:start + SEQUENCE_LENGTH]]

generated_notes = []

for _ in range(100):
    prediction_input = np.reshape(pattern, (1, SEQUENCE_LENGTH, 1))
    prediction_input = prediction_input / float(len(unique_notes))

    prediction = model.predict(prediction_input, verbose=0)
    index = np.argmax(prediction)

    result = int_to_note.get(index)

    if result:
        generated_notes.append(result)

    pattern.append(index)
    pattern = pattern[1:]

# Convert predictions to music21 notes
output_notes = []

for pattern in generated_notes:
    try:
        if '.' in pattern:  # chord
            notes_in_chord = pattern.split('.')
            chord_notes = [note.Note(int(n)) for n in notes_in_chord]
            output_notes.append(chord.Chord(chord_notes))
        else:  # single note
            output_notes.append(note.Note(pattern))
    except Exception:
        # Skip invalid notes
        continue

midi_stream = stream.Stream(output_notes)
midi_stream.write('midi', fp='generated_music/generated_output.mid')

print("🎶 Music generated successfully!")
