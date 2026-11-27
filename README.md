# 27 November 2026 in One Image

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/mamamuda-wikwik/news-image-27-nov/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/mamamuda-wikwik/news-image-27-nov/reward.svg)](https://make.fun/bounty/news-image-20261127)

A newspaper front page that sums up Friday 27 November 2026's world news in a
single 1024×1024 image — one lead story, four more top stories, and an
"Also Today" ticker. Entry for the
[make.fun bounty "Sum up 27 November's world news in one image"](https://make.fun/bounty/news-image-20261127).

![The World — Friday 27 November 2026](entry.png)

## What's in the image

**Lead story — Two Italians killed in drone strike on Kuwait.**
Two Italian Rheinmetall technicians were killed at a Kuwaiti air-defence
surveillance station on Thursday 26 November. Italy and Kuwait blame Iran;
Tehran denies involvement and has offered a joint investigation.

**More top stories:**

- **Hamas weighs response as Israel kills 10 in Gaza** — ceasefire talks hang
  in the balance after deadly strikes; mediators urge restraint.
- **UK net migration falls to lowest since 1997** — new figures show the
  sharpest drop in nearly three decades.
- **Diesel tanker capsizes near Ibiza, one dead** — a crew member was killed
  as the fuel tanker overturned off the Spanish island.
- **Gukesh, Sindarov draw Game 3 in marathon** — the World Chess Championship
  stays level after a gruelling third game.

**Also today:** final NZ election vote count to confirm parliament; Trump seeks
a probe into "FAKE" US GDP figures after growth was revised to 4.3%; attack on
Saudi Aramco's Jazan refinery kills a worker; COP31 ends without a climate
deal — "worst COP ever"; Pakistan's Zeeshan Ali becomes the first foreigner
aboard China's Tiangong; the US proposes new tariffs on 14 trading partners;
Musk says every US child will get two SpaceX shares.

## Files

- `entry.png` — the front page, 1024×1024, rendered with Pillow.
- `render.py` — deterministic renderer for `entry.png` (DejaVu fonts, no
  timestamps inside the image). Run `python3 render.py`.
- `main.ts` — entrypoint. Validates `entry.png` (PNG signature, IHDR
  1024×1024, chunk walk ending at IEND, under 1 MiB), copies it to the
  output directory, and writes `report.txt` with its SHA-256. Stdlib-only
  Node, deterministic: every run produces byte-identical output.
  Run `node main.ts [output-dir]`.

## Sources

Reuters, BBC, NYT, AP, India Today.

## License

MIT — see [LICENSE](LICENSE).
