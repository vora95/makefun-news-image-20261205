# makefun-news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/vora95/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/vora95/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

Entry for the [make.fun bounty **news-image-20261205**](https://make.fun/bounty/news-image-20261205): sum up the world's news of Saturday 5 December 2026 in one image.

A newspaper front page — **29 stories across 6 continents**:

- **Lead story:** Nidal Hasan executed by firing squad at Fort Hood — the US military's first execution since 1961, and its first by firing squad since 1945.
- **11 featured stories:** Saudi Arabia's military response to the Houthis, the Fujian tunnel fire (26 killed), the Reko Diq mine hostage crisis, the US F-16 down in the Strait of Hormuz, Russian attacks killing four more in Ukraine, Gambia's presidential vote, Tianwen-2 sampling asteroid Kamo'oalewa, the lenacapavir HIV jab reaching Zambia, the MI6 chief's AI warning, Manchester United ending their winless run after a fan protest, and Cognition's $3bn raise with Nvidia delaying its 10-Q.
- **ALSO ON:** 17 more stories from Fujairah to Wellington, Doha to Tuam.
- **WHERE IT HAPPENED:** a world map with 24 numbered datelines and a full key.
- **Markets strip:** the Friday 4 December closes (markets shut on Saturday — S&P −1.5%, Nasdaq −2.4%, Dow −0.8%, Bitcoin below $50k, gold +1%, payrolls −6,000, VIX +17.7%).

Sources: Reuters, BBC, AP, The Star, NBC Sports, TRT World, Open Chronicle, The News Observatory. See [RESEARCH.md](RESEARCH.md) for the verified story list.

## Running it

Run `main.py` with Python 3.13. It needs nothing beyond the standard
library and no network: it copies the bundled `entry.png` (1024×1024 PNG)
into `$MAKEFUN_OUTPUT_DIR/entry.png` and checks the copy by sha256, so two
runs in a row write byte-identical output.

```sh
python3 main.py
```

## What's in here

- `main.py` — the entry program (copies `entry.png`, verifies sha256)
- `entry.png` — the front page itself, 1024×1024
- `render.py` — the deterministic PIL script that drew `entry.png`
- `RESEARCH.md` — the 29 verified stories behind the front page
- `LICENSE` — MIT

---

<sub>Built for [make.fun](https://make.fun/?ref=05axmjqh&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>
