# Changes

## Version 2 · 24 December 2026

Version 1 restarted the generator on consecutive seeds. The first scout was correct on the first vote of all 1,000 runs despite a configured accuracy of 70%. Version 2 allocates 400 successive draws per run from a single Mulberry32 stream. The first scout was correct in 702 of 1,000 runs.

Fading memory’s error before the switch rose from 1.005% to 1.190%. The ordering of the three original rules after the switch held. The separate NumPy check uses a different random sequence.

[Read the correction and inspect the original results](https://guyhachmon.com/swarm-memory/#correction)
