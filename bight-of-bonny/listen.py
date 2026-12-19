import numpy as np
from scipy import signal
from scipy.io import wavfile

for folder, hr, pair, filename in [
    (".", 94, ["G.TAM", "G.SPB"], "Algeria-Brazil.wav"),
    ("aug", 126, ["G.TAM", "IU.LSZ"], "Algeria-Zambia.wav"),
]:
    obj = np.load(folder + "/vel.npz")
    x = obj["X"][
        [list(obj["names"]).index(k) for k in pair], hr * 3600 : (hr + 24) * 3600
    ]
    assert np.isfinite(x).all()
    y = signal.sosfiltfilt(
        signal.butter(4, [0.030, 0.049], btype="bandpass", fs=1, output="sos"), x
    )
    y *= signal.windows.tukey(y.shape[1], 0.015)
    y = signal.resample_poly(y, 12, 1, axis=1)
    y = 0.78 * y / np.max(abs(y), axis=1, keepdims=True)
    print(filename, 20 * np.log10(np.std(y, axis=1)), y.shape)
    wavfile.write(filename, 48000, (y.T * 32767).round().astype(np.int16))
