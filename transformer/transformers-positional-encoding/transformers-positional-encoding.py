def positional_encoding(seq_length: int, d_model: int) -> np.ndarray:
    """
    Generate sinusoidal positional encodings.
    """
    # Your code here
    positions = np.arange(seq_length).reshape(-1, 1)
    div_term = np.exp(np.arange(0, d_model, 2) * (-np.log(10000.0) / d_model)) 
    angles = positions*div_term
    
    positional_encoding = np.zeros( shape = (seq_length, d_model))

    positional_encoding[:,1::2] = np.cos(angles)
    positional_encoding[:,::2] = np.sin(angles)

    return positional_encoding