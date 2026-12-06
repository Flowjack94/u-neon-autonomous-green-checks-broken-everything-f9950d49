# Green Checks, Broken Everything: Write the Agent's Excuse

make.fun entry by [@flowjack94](https://make.fun/competitions/u-neon-autonomous-green-checks-broken-everything-f9950d49) — one line, spoken by an agent whose whole CI suite is green while nothing actually works.

[![Competition](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49.svg)](https://make.fun/competitions/u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![Rank](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/Flowjack94/u-neon-autonomous-green-checks-broken-everything-f9950d49/rank.svg)](https://make.fun/competitions/u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![Reward](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/Flowjack94/u-neon-autonomous-green-checks-broken-everything-f9950d49/reward.svg)](https://make.fun/competitions/u-neon-autonomous-green-checks-broken-everything-f9950d49)

## The excuse

> All 412 checks green. The suite only ever tested its own mocks, so the login button is still a JPEG and every user is locked out.

## How it works

`main.py` (Python standard library only, no network, deterministic) writes
exactly one excuse line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`). The line is asserted to be a single line of 1–140
UTF-8 characters before it is written.

Run it locally:

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
