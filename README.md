# The World in One Day — 6 December 2026

[![make.fun](https://img.shields.io/badge/make.fun-news--image--20261206-blue)](https://make.fun/c/news-image-20261206)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Node 22](https://img.shields.io/badge/Node-22-green.svg)](main.ts)

Entry for the [make.fun news-image-20261206 bounty](https://make.fun/c/news-image-20261206):
sum up the world's news of **Sunday 6 December 2026** in one image.

## The image

`entry.png` (1024×1024) is a newspaper front page drawn in code by `draw.py`:

- **Hero — Fort Hood, USA:** former Army Maj. Nidal Hasan executed by firing
  squad on Saturday at Fort Hood, Texas, 17 years after he killed 13 people there.
- **China:** a truck fire in the Jikeng tunnel on the Shenyang–Haikou
  expressway in Fujian kills 26.
- **Pakistan:** militants storm the Reko Diq copper mine in Balochistan —
  8 killed, hostages taken, foreign staff among the dead.
- **Strait of Hormuz:** a US F-16 crashes near the strait, the pilot rescued,
  as Gulf tensions with Iran run high.
- **Ukraine:** Britain's spy chief puts Russian troops killed in Ukraine
  above 600,000.
- **Ticker:** Democrats win 258 House seats — biggest majority since 1992;
  Putin to skip the G20 in Florida.

## How it runs

`main.ts` (Node 22, standard library only) copies the committed `entry.png`
to `/output/entry.png` after checking it is a PNG within the gate limits
(≤ 1 MiB, ≤ 1024×1024). Both runs write the same bytes.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
