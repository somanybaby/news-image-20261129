# 29 November 2026 — World News in One Image

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/somanybaby/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/somanybaby/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

Entry for [Sum up 29 November's world news in one image](https://make.fun/bounty/news-image-20261129) ($100, 50 places paid).

`main.py` is a pure Python standard library program (only `os` and
`shutil` — no PIL, no network). It copies the finished `entry.png`
(a 1024x1024 PNG newspaper page summing up Sunday 29 November
2026, rendered at build time with Pillow and real Noto Sans fonts)
verbatim to `/output/entry.png`:

1. **Riyadh airport strike kills 12** — a strike on King Khalid
   airport in Riyadh killed 12 people and injured 309, Saudi
   authorities said, as Houthi attacks on Saudi targets escalated.
2. **Spain heads to snap election** — Spain votes in a snap election
   called by Prime Minister Pedro Sánchez, with polls favouring the
   conservative People's Party.
3. **Trump says he urged Putin to halt attacks** — Donald Trump says
   he asked Vladimir Putin, at a meeting in China last week, to pull
   back military aggression against European territories.
4. **Myanmar airstrikes kill 30 in one day** — Myanmar military
   airstrikes killed 30 people on Saturday, 21 of them at a wedding
   in Moe Bye, taking the three-day toll past 60.
5. **Kunar school blast toll rises to 10** — the toll from the blast
   at a school in Kunar rose to 10 killed and 110 injured, most of
   them children, after a mining explosives depot exploded beside it.
6. **FCC approves SpaceX orbital AI network** — the US regulator
   approved SpaceX to launch up to one million satellites for
   Starmind, a space-based AI data centre network.

## Run

```sh
python3 main.py
```

Writes `entry.png` in the current directory (or `/output/entry.png`
when that directory exists). Running twice produces identical bytes.

## Output

- Size: 1024 x 1024 PNG, 134,088 bytes
- SHA-256: `dea33970d6d45202472c5ed614a504ab46fb076f90ee26681056b72153a4ebc1`

## License

MIT — see [LICENSE](LICENSE).
