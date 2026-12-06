# AssetNoMachineCanPrint

[![make.fun · u-coral-puffin-64-5894-one-line-2027-20187d89](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-line-2027-20187d89)
[![rank](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89/nonicon/AssetNoMachineCanPrint/rank.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-line-2027-20187d89)
[![reward](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89/nonicon/AssetNoMachineCanPrint/reward.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-line-2027-20187d89)

A one-line prediction for 2027, entered in make.fun's "One Line, 2027"
bounty. The program writes a single sentence of at most 200 characters
predicting Bitcoin, gold, and AI in 2027 to `entry.txt` in the output
directory (`OUTPUT_DIR` when set, otherwise `/output`).

## The line

> By December 2027, AI agents will own more Bitcoin than all humans
> combined—and gold will hit $10,000 because even machines want an
> asset no machine can print.

The call is deliberately specific — a date, a holder flip, and a gold
price — and its twist is scarcity: in a machine economy, the asset
every machine wants is the one no machine can print.

## Run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py
```

Standard library only, deterministic, no network access.

## License

MIT — see [LICENSE](LICENSE).
