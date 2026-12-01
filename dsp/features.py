import numpy as np
import scipy.fft
from dsp.spectral import stft

def mel_to_hz(m):
    """
    Convert the input signal array in Mel scale to linear frequency scale. 

    Args:
        m: The input signal array in Mel scale (mel)
    
    Returns:
        f: The output signal array in linear frequency scale (Hz).
    """

    f = 700 * (10 ** (m/2595) - 1)
    return f

def hz_to_mel(f):
    """
    Convert the input signal array in linear frequency scale to Mel scale.

    Args:
        f: The input signal array in linear frequency scale (Hz)

    Returns:
        m: The output signal array in Mel scale (mel)
    """

    m = 2595 * np.log10(1 + (f/700))
    return m

def mel_filterbank(sr, n_fft, n_mels):
    """
    Compute Mel Filterbank
    
    Args:
        sr: sampling rate for separate each frequency bins and maximum of filterbank. (Hz)
        n_fft: frame length for FFT (Sample)
        n_mels: number of filters 
    
    Returns:
        fb: numpy array shape (n_mels, (n_fft // 2) + 1)
    """

    freqs = np.fft.rfftfreq(n_fft, 1/sr)
    mel_pts = np.linspace(hz_to_mel(0), hz_to_mel(sr/2), n_mels+2)
    hz_pts = mel_to_hz(mel_pts)
    fb = []

    for i in range(n_mels):
        left, center, right = hz_pts[i], hz_pts[i+1], hz_pts[i+2] 
        w1 = (freqs - left)/(center - left)
        w2 = (freqs - right)/(center - right)
        fb.append(np.maximum(0, np.minimum(w1, w2)))

    return np.array(fb)

def dct(x):
    """
        Calculates Discrete Cosine Transform (DCT) for compression files such as JPEG, MP3

        Formula: X[k] = sum(x[n]*cos((np.pi/N)*(n+(1/2))*k)

        Args:
            x: The input signal array for DCT.

        Returns: 
            The output signal array of DCT. 
    """
    X = []  # Empty list for collect output signal array from DCT.
    N = len(x)
    n = np.arange(N) # Set n = sample of signals

    for k in range(0, N): # k = 0,1,...,N-1
        probe = np.cos((np.pi/N)*(n+(1/2))*k)   # Cosine Signal for dot product inside summation formula.
        DCT = np.dot(x, probe) 
        
        # Multiply scaling, the result will be same as norm="ortho" in scipy.
        if k == 0:
            DCT *= np.sqrt(1/N)
        else:
            DCT *= np.sqrt(2/N)
        X.append(DCT)
  
    return np.array(X)

def mfcc(x, sr, n_fft, hop, n_mels, n_mfcc):
    """
        Compute MFCC: STFT > power > Mel Spectrogram > dB > DCT > keep first n_mfcc.

        Args: 
            x: The input signal array, one-dimensional time-domain signal (samples)
            sr: sampling rate (Hz)
            n_fft: frame length = FFT size (samples)
            hop: number of samples to move between adjacent frames (samples)
            n_mels: The number of Mel filters (bands) in the filterbank
            n_mfcc: number of DCT coefficients to keep per frame (index 0 ... n_mfcc -1)

        Returns:
            C: MFCC array, shape (n_frames, n_mfcc).
            Each row = one frame (time), each column = one MFCC coefficient. 
            C[:, 0] = sqrt(n_mels) * mean dB of the frame (overall loudness).

    """
    P = stft(x, n_fft, hop) ** 2                    # Calculate power signal 
    M = P @ mel_filterbank(sr, n_fft, n_mels).T     # Calculate Mel Spectrogram 
    log_M = 10 * np.log10(np.maximum(M, 1e-10))     # Change from linear to log scale
    C = []
    for rows in log_M:
        DCT = dct(rows)
        C.append(DCT[:n_mfcc])                  # append each rows from DCT from 1 to n_mfcc

    C = np.array(C)                             # Change from list to np.array()
    return C

def hz_to_pitch_class(f):
    """
    Convert a frequency in Hertz (Hz) to its nearest musical pitch class.

    Args:
        f: Input frequency in Hertz (Hz). 

    Returns:
        int: Integer represent musical pitch class (e.g. 0 = C, 1 = C#, 2 = D)
    """
    pitch = 69+12*np.log2(f/440)
    pitch = round(pitch)%12
    return pitch

def chroma_filterbank(sr, n_fft):
    """
        Build a chroma filterbank: map each FFT bin to one of 12 pitch classes.

        Args:
            sr: Sample Rate (Hz).
            n_fft: FFT size (samples).

        Returns: 
            fb: shape (12, n_fft//2 +1);    row = pitch class (0 = C ... 11 = B)
                                            column = frequency bin. fb[pc, k] = 1 if bin k belongs to pitch class pc, else 0.
                                            Bin 0 (0 Hz) is skipped (all zeros). 
            Use: chroma = power_spectrum @ fb.T -> shape (n_frames, 12). 
    """
    freqs = np.fft.rfftfreq(n_fft, 1/sr)
    fb = np.zeros((12, len(freqs)))

    for k in range(1, len(freqs)): # Loop from 1 to the last bins.
        pc = hz_to_pitch_class(freqs[k])
        fb[pc, k] = 1

    return fb

if __name__ == "__main__":
    f = 880
    print("Test Program.")
    print(hz_to_pitch_class(f))

    fb = chroma_filterbank(8000, 2048)
    print("Test Program. chroma_filterbank")
    print(fb.shape)
    print(fb.sum())
    print(np.argmax(fb[:, 113]))

    testing_1 = [1, 1, 1, 1]
    print("Test Program. dct()")
    print(f"Result of dct() with testing no.1 : {dct(testing_1)}")
    print(f"Check by np.allclose() with scipy.fft() : {np.allclose(scipy.fft.dct(testing_1, norm="ortho"), dct(testing_1))}")