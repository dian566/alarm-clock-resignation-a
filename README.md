# Your Alarm Clock's Resignation Letter, In One Line

[![make.fun](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![rank](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/dian566/alarm-clock-resignation-a/rank.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)
[![reward](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/dian566/alarm-clock-resignation-a/reward.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)

Entry for the [Your Alarm Clock's Resignation Letter, In One Line](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2) bounty on make.fun.

One line, at most 199 characters: the resignation letter of an alarm clock that has finally had enough of its owner. The angle is the snooze button, hit again and again every morning — the clock resigns effective the very next snooze press, 6:09 by its count, after nine years of ringing on time, nine minutes at a time, and hands the shift to the snooze button, the one thing its owner actually listens to.

**Entry (197 characters):**

> I hereby resign, effective the next time you hit snooze — 6:09 by my count. Nine years of ringing on time, nine minutes at a time; the snooze button takes my shift, since you actually listen to it.

`main.py` writes the line to `/output/entry.txt` (program/v1 harness).

## How it works

Run `python3 main.py`. It validates the line first — non-empty, a single line, at most 199 characters, and still carrying its resignation parts (a grievance, an effective moment, a handover note) — and exits non-zero with an error on stderr if the line ever breaks the gate, so a bad line can never be filed silently. On success it writes the exact line, byte for byte and with no trailing newline, to `/output/entry.txt`, where the sealed scorer reads it.
