import parselmouth


def extract_features(filepath):

    sound = parselmouth.Sound(filepath)

    pitch = sound.to_pitch()
    mean_pitch = parselmouth.praat.call(
        pitch,
        "Get mean",
        0,
        0,
        "Hertz"
    )

    point_process = parselmouth.praat.call(
        sound,
        "To PointProcess (periodic, cc)",
        50,
        300
    )

    jitter = parselmouth.praat.call(
        point_process,
        "Get jitter (local)",
        0,
        0,
        0.0001,
        0.02,
        1.3
    )

    shimmer = parselmouth.praat.call(
        [sound, point_process],
        "Get shimmer (local)",
        0,
        0,
        0.0001,
        0.02,
        1.3,
        1.6
    )

    harmonicity = parselmouth.praat.call(
        sound,
        "To Harmonicity (cc)",
        0.01,
        50,
        0.1,
        1.0
    )

    hnr = parselmouth.praat.call(
        harmonicity,
        "Get mean",
        0,
        0
    )

    return mean_pitch, jitter, shimmer, hnr
