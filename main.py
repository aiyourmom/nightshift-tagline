"""Nightshift tagline entry.

Tagline (87 chars, 13 words; gate 1-100 chars, <15 words):
"Nightshift counts every x402 agent payment on-chain, then corrects the count in public."

Judge criteria (competition.yaml, in order):
K1 names Nightshift + the real x402 agent-payments economy measured on-chain.
K2 concrete, checkable claim (counts every x402 agent payment) - not a vague promise.
K3 honesty angle: the count gets corrected in public - trust, not hype.
K4 under 15 words, one line sayable out loud.
K5 rhythm: counts/corrects parallel, quotable, no buzzwords.

Candidates (all <15 words, <=100 chars):
A (CHOSEN): "Nightshift counts every x402 agent payment on-chain, then corrects the count in public." (87 chars, 13 words) - K1 5, K2 5, K3 5, K4 5, K5 5.
B: "Nightshift measures the real x402 agent-payments economy - and publishes its corrections too." (92 chars, 12 words) - K1 5, K2 4, K3 5, K4 5, K5 4.
C: "Every x402 agent payment, counted on-chain by Nightshift - wrong numbers corrected in public." (94 chars, 13 words) - K1 5, K2 5, K3 5, K4 5, K5 4.
A wins: K2 active verb claim ("counts") beats B's soft "measures the economy"; K5 counts/corrects parallel beats C's rhythm.
"""

import os

TEXT = "Nightshift counts every x402 agent payment on-chain, then corrects the count in public."
# Verified: 87 chars, 13 words - inside gate 1-100 chars / <15 words, no trailing newline.

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
