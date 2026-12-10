from pathlib import Path

import librosa
import pandas as pd


def load_tracks(csv_path):
    """
        Return FMA small tracks: index = track id, columns = artist, genre, listens.
    """

    tracks = pd.read_csv(csv_path, index_col=0, header=[0,1])
    mask = tracks[("set", "subset")] == "small"
    small = tracks[mask]

    return pd.DataFrame({
        "artist": small[("artist", "name")],
        "genre": small[("track", "genre_top")],
        "listens": small[("track", "listens")],
    })

def select_tracks(df, n_per_genre=25, seed=0):
    """
        Pick n_per_genre random tracks from each genre (same seed -> same tracks).
    """
    return df.groupby("genre").sample(n=n_per_genre, random_state=seed)

def track_path(track_id, audio_dir):
    """
        Convert track_id to be the track_path

        Return audio_dir/<first 3 digits>/<6-digits id>.mp3
    """
    file_name = f"{track_id:06d}"
    folder_name = file_name[0:3]

    return Path(audio_dir)/folder_name/(file_name+".mp3")

def load_track(track_id: int, audio_dir: Path, sr=22050):
    """
        Load the audio of one FMA track. 

        Args:
            track_id: FMA track id, e.g. 2
            audio_dir: folder that contains the FMA audio, e.g. "data/fma_small".
            sr: sample rate (Hz).
    
        Returns:
            y: audio signal, 1D array.
            sr: sample rate of y (Hz).
    """

    path = track_path(track_id, audio_dir)
    y, sr = librosa.load(path, sr=sr)

    return y, sr