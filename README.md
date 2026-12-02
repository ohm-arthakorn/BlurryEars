# Blurry Ears 
> An algorithm to find the right music and artists for you by listening to the music itself. 

**Blurry Ears** is a music recommendation algorithm built with one core mission: to surface undiscovered tracks and connect listeners with songs and artists that truly resonate with them.

Because sometimes, simply finding the right song on a heavy, heartbreaking day is enough to gently heal the heart - and help it grow just a little bit stronger.

---

## Why 
* **Most recommenders follow popularity.** They learn from listening behaviour, such as play counts, skips and playlists. A new song with zero plays has no data, so it is rarely recommended, and popular artists keep getting more popular.
* **Blurry Ears listens to the music instead.** It uses DSP to measure the audio itself (tempo, energy, key and timbre), so a song with zero plays gets the same chance as a hit.
* **Every recommendation comes with a reason.** For example: "similar because both are slow and in a minor key". No black box.
---

## How it works 
Blurry Ears turns each song into a **mood fingerprint**, a short list of numbers measured directly from the audio, then finds the songs whose fingerprints are closest.

1. **Listen**: load the audio file and STFT.
2. **Measure**: compute three mood dimensions:

| Dimension | What it captures | Measured with |
|---|---|---|
| Energy | calm ↔ excited | loudness (RMS), brightness (spectral centroid), tempo |
| Valence | sad ↔ bright | key and major/minor, from chroma |
| Timbre | the "colour" of the sound | MFCC |

3. **Compare**: use cosine similarity to determine degree of similarity between songs.
4. **Explain**: show which dimension made the songs similar, e.g. 

    ```
        $ blurry-ears recommend "song.mp3"
        1. "Song B"  similar because: both slow.
    ```
---

## Name
The project name **Blurry Ears** is inspired by the English title of the song "พี่ ๆ ตัดแว่นให้หน่อย (Pee Pee Tud Wan Hai Hnoi)" or "Blurry Eyes" by the Thai duo [**Serious Bacon**](https://youtube.com/@seriousbaconband), one of the developer's favorite artists.

The phrase captures the experience of listening to unfamiliar music for the first time - an initial sense of strangeness or ambiguity that gradually becomes clear and turns into a meaningful part of the listener's everyday life.

---

## Status
Early development: DSP building blocks (STFT, mel, MFCC, chroma) are done. The mood fingerprint is next. Not ready for use yet.

---

## Roadmap
- [ ] **v0.1.0: Mood fingerprint**

---

## Data
Development uses the [Free Music Archive (FMA)](https://github.com/mdeff/fma)
dataset:
Creative Commons music by independent artists. No audio files are stored in this repository.