#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Writes one line (1-160 chars) to entry.txt: an exact BTC/USD price for
Friday 2026-12-18 and the single market mechanism behind it.

Market context (2026-12-13, verified by web search): BTC trades near
$47,700. Deribit's weekly BTC options expiry on Friday Dec 18 carries
about $1.5B of open interest with max pain at $52,000 and a 0.76
put/call ratio (Dec 12 snapshots). The call: dealer delta-hedging into
that expiry pulls spot partway toward max pain, to $49,850 -- a partial
pin, not a full one, because $52,000 sits ~9% above spot. The line is
falsifiable: it is wrong if BTC closes Friday above $52,000.
"""

import os
from pathlib import Path

LINE = (
    "$49,850 Friday: Deribit's $1.5B Dec 18 expiry sits at $52,000 max "
    "pain with 0.76 put/call, so dealer hedging pulls BTC up from "
    "$47,700; wrong above $52,000."
)


def output_dir() -> Path:
    """Resolve where entry.txt goes.

    MAKEFUN_OUTPUT_DIR wins when set; otherwise /output when it exists
    and is writable; otherwise an output/ directory next to this script.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return Path("/output")
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"

    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(LINE, encoding="utf-8", newline="")

    # Read back and verify exact bytes: same text, UTF-8, no trailing
    # newline, no surrounding whitespace, within the 160-char gate.
    written = out_path.read_bytes().decode("utf-8")
    assert written == LINE, "entry.txt does not match the intended line"
    assert not written.endswith("\n"), "trailing newline present"
    assert written == written.strip(), "leading/trailing whitespace"
    assert "\n" not in written and "\r" not in written, "must be one line"
    assert 1 <= len(written) <= 160, f"{len(written)} chars, must be 1-160"
    print(f"Wrote {len(written)} chars to {out_path}")


if __name__ == "__main__":
    main()
