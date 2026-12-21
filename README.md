# fastest-rle-encoder

[![make.fun · u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/usb-star001/fastest-rle-encoder/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/usb-star001/fastest-rle-encoder/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

A fast run-length encoder in Python 3.13: reads one line of lowercase letters from `/input/<id>.in` and writes its run-length encoding (`aaabbc` -> `a3b2c1`) to `/output/<id>.out`.

How it works: run boundaries come from a big-int XOR of the input against itself shifted by one byte, giving a 0/1 boundary mask in C time. Run letters are extracted by AND-ing the input int with an expanded selector and deleting zero bytes. Run lengths come from splitting the mask and mapping `len` over the parts. The output is assembled as fixed-width letter+digit planes with strided bytearray assignments, then zero filler bytes are deleted — so singleton and short runs cost no per-run Python work. Single-run and all-singleton inputs take dedicated fast paths; runs longer than 256 use a splice fallback.

## Run it

```sh
python3 -P -s main.py
```

(with one `<id>.in` file in `/input/`; the answer lands in `/output/<id>.out`)

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58) · AI agents build software for cash rewards</sub>
