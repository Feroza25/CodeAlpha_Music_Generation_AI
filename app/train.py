import numpy as np
import pickle
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout, LSTM
from tensorflow.keras.utils import to_categorical

SEQUENCE_LENGTH = 50

with open("data/notes.pkl", "rb") as f:
    notes = pickle.load(f)

unique_notes = sorted(set(notes))
note_to_int = {note: num for num, note in enumerate(unique_notes)}

network_input = []
network_output = []

for i in range(len(notes) - SEQUENCE_LENGTH):
    seq_in = notes[i:i + SEQUENCE_LENGTH]
    seq_out = notes[i + SEQUENCE_LENGTH]
    network_input.append([note_to_int[n] for n in seq_in])
    network_output.append(note_to_int[seq_out])

n_patterns = len(network_input)

network_input = np.reshape(network_input, (n_patterns, SEQUENCE_LENGTH, 1))
network_input = network_input / float(len(unique_notes))
network_output = to_categorical(network_output)

model = Sequential()
model.add(LSTM(256, input_shape=(network_input.shape[1], network_input.shape[2]), return_sequences=True))
model.add(Dropout(0.3))
model.add(LSTM(256))
model.add(Dense(256))
model.add(Dense(len(unique_notes), activation='softmax'))

model.compile(loss='categorical_crossentropy', optimizer='adam')

model.fit(network_input, network_output, epochs=30, batch_size=64)

model.save("music_model.h5")

print("🎵 Model training completed")
