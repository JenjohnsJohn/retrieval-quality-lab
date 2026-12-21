def metrics(expected, ranked, k):
    wanted = set(expected)
    if not wanted or k < 1:
        raise ValueError("expected labels and positive cutoff")
    top = ranked[:k]
    rr = next((1/i for i, key in enumerate(top, 1) if key in wanted), 0)
    return rr, len(wanted.intersection(top))/len(wanted)
