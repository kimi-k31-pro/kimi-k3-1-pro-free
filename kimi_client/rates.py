def estimate_usd(in_tok: int, out_tok: int, cached_tok: int = 0) -> float:
    return (in_tok * 2.0 + out_tok * 10.0 + cached_tok * 0.20) / 1_000_000.0
