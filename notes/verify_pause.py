"""Check the two audio files accompanying this article with Python's standard library."""

from array import array
from itertools import groupby
from pathlib import Path
import wave


def read_pcm(path):
    with wave.open(str(path), "rb") as wav:
        if (wav.getnchannels(), wav.getsampwidth(), wav.getcomptype()) != (1, 2, "NONE"):
            raise ValueError("Expected mono, 16-bit PCM")
        data = array("h")
        data.frombytes(wav.readframes(wav.getnframes()))
        return wav.getframerate(), data


def long_silences(samples, length):
    start = 0
    for silent, group in groupby(samples, key=lambda sample: sample == 0):
        count = sum(1 for _ in group)
        if silent and count >= length:
            yield start
        start += count


def verify():
    folder = Path(__file__).resolve().parent / "audio"
    rate, a = read_pcm(folder / "a.wav")
    rate_b, b = read_pcm(folder / "b.wav")
    if rate != rate_b or rate % 2 or len(a) != len(b) or a == b:
        raise ValueError("Expected different takes of equal duration and sample rate")
    half_second = rate // 2
    for left in long_silences(a, half_second):
        original = a[:left] + a[left + half_second:]
        for right in long_silences(b, half_second):
            if left != right and original == b[:right] + b[right + half_second:]:
                print(f"Verified: moving {half_second} silent samples accounts for the entire difference.")
                return
    raise ValueError("Removing half a second of silence did not recover identical audio")


if __name__ == "__main__":
    verify()
