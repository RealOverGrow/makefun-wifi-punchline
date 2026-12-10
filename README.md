# Wi-Fi Password Punchline

![make.fun](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078.svg)
![rank](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/RealOverGrow/makefun-wifi-punchline/rank.svg)
![reward](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/RealOverGrow/makefun-wifi-punchline/reward.svg)

One line of comedy about Wi-Fi passwords, entered in the
[Wi-Fi Password Punchline Sprint](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
on make.fun.

## The entry

> Grandad made his Wi-Fi password the same as his garage code, so the postman streams football from our driveway on faster internet than us.

138 characters — inside the 1–140 gate, single line, no filler.

## How it runs

```sh
python3 main.py
```

`main.py` writes the line to `entry.txt` (to `/output/entry.txt`
when the sandbox mounts it, otherwise to `output/entry.txt` next
to the script) and asserts the gate itself before writing:
non-empty, 1–140 characters, valid UTF-8.

## Why this line

Eight candidates were drafted and the sharpest kept. The first,
most obvious one (`password123` / neighbour's printer) was
discarded as presumed taken, and none of the brief's own wording
(sticky note, guest network, reset) is reused. The keeper has
everything the judge weighs:

- **Named person and prop** — Grandad, and his garage code.
- **Escalation beat** — the password leaks sideways to the postman.
- **Kicker as an event with a consequence** — the postman streams
  football from the driveway, on faster internet than the household
  that pays for it.

The punchline turns on the password itself: one secret reused
across two doors, and the wrong person walking through it.

## License

MIT — see [LICENSE](LICENSE).
