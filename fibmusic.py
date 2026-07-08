from mido import MidiFile, MidiTrack, Message, MetaMessage

# -------------------------------------------------------
# Digital Root Function
# -------------------------------------------------------
def digital_root(n):
    while n > 9:
        n = sum(int(d) for d in str(n))
    return n


# -------------------------------------------------------
# Generate Fibonacci using:
# F(n+1) = 2F(n) - F(n-2)
# -------------------------------------------------------
count = 100

fib = [1, 2, 3]

while len(fib) < count:
    next_number = 2 * fib[-1] - fib[-3]
    fib.append(next_number)

print("Generated Fibonacci Numbers:")
print(fib)

# -------------------------------------------------------
# Compute Digital Roots
# -------------------------------------------------------
roots = [digital_root(n) for n in fib]

print("\nDigital Roots:")
print(roots)

# -------------------------------------------------------
# C Major Scale
# -------------------------------------------------------
scale = {
    1: 60,   # C4
    2: 62,   # D4
    3: 64,   # E4
    4: 65,   # F4
    5: 67,   # G4
    6: 69,   # A4
    7: 71,   # B4
    8: 72,   # C5
    9: 74    # D5
}

# -------------------------------------------------------
# Create MIDI
# -------------------------------------------------------
mid = MidiFile()

track = MidiTrack()
mid.tracks.append(track)

track.append(MetaMessage('set_tempo', tempo=500000, time=0))
# Add this to your script to force a Piano sound
track.append(Message('program_change', program=0, time=0))

for root in roots:

    note = scale[root]

    velocity = 70 + root

    duration = 240 + root * 20

    track.append(Message(
        'note_on',
        note=note,
        velocity=velocity,
        time=0))

    track.append(Message(
        'note_off',
        note=note,
        velocity=velocity,
        time=duration))

mid.save("fibonacci.mid")

print("\nCreated fibonacci.mid")
