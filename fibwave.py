import numpy as np
from scipy.io import wavfile

# -------------------------------------------------------
# Setup: Frequencies for C Major Scale
# -------------------------------------------------------
# Frequencies in Hz for C4 to D5
frequencies = {
    1: 261.63, # C4
    2: 293.66, # D4
    3: 329.63, # E4
    4: 349.23, # F4
    5: 392.00, # G4
    6: 440.00, # A4
    7: 493.88, # B4
    8: 523.25, # C5
    9: 587.33  # D5
}

# -------------------------------------------------------
# Fibonacci & Digital Roots
# -------------------------------------------------------
fib = [1, 1, 2]
while len(fib) < 20: # Kept short for testing
    fib.append(2 * fib[-1] - fib[-3])

roots = [sum(int(d) for d in str(n)) for n in fib]
while any(r > 9 for r in roots): # Flatten roots to 1-9
    roots = [sum(int(d) for d in str(r)) if r > 9 else r for r in roots]

# -------------------------------------------------------
# Generate Audio
# -------------------------------------------------------
sample_rate = 44100
duration = 0.5  # seconds per note
t = np.linspace(0, duration, int(sample_rate * duration), False)

audio_data = []
for root in roots:
    freq = frequencies[root]
    # Generate sine wave
    note = np.sin(2 * np.pi * freq * t)
    audio_data.append(note)

# Concatenate all notes
final_audio = np.concatenate(audio_data)

# Save as WAV
wavfile.write("fibonacci.wav", sample_rate, (final_audio * 32767).astype(np.int16))

print("Created fibonacci.wav successfully!")
