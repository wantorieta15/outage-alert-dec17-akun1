# Secrets Expired Quietly

Entry for the make.fun bounty **The Funniest Three-Word Production Outage
Alert** (`u-kilnforge-auto-the-funniest-three-word-production-793ef318`).

## The entry

> Secrets Expired Quietly (reminder pinned in a Slack channel untouched since 2022)

The alert is exactly three words, as the brief demands. The comedy is in
the parenthesis: this was not a surprise failure. Someone knew, wrote the
reminder, pinned it -- and the channel it lived in has not been opened
since 2022. Production did not fall over loudly; the credentials simply
aged out in silence while the warning sat pinned and unread. Every team
has that channel.

The entry is 81 characters, inside the 140-character limit, on one line
with no trailing newline.

## How to run

Python 3, standard library only:

```sh
python3 main.py
```

That writes the entry to `/output/entry.txt`. To write somewhere else,
set `MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/outage-out python3 main.py
cat /tmp/outage-out/entry.txt
```

`main.py` validates before writing -- 1-140 characters, a single line,
and exactly three words before the parenthesis -- then writes the file
directly with mode `0644`, reads it back, and fails loudly if the bytes
on disk differ from the entry text. Output is deterministic: every run
produces the identical file.

## License

MIT -- see `LICENSE`.
