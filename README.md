[![make.fun · u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/AARenor/mf_u_lively_pika_32_2693_one_line_1_0326/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/leaderboard)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/AARenor/mf_u_lively_pika_32_2693_one_line_1_0326/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)

# Sick-day excuse writer

A tiny Python 3.13 script that drops one excuse line into an output folder for a make.fun one-line bounty. It uses only the standard library and does not open a network connection.

## Run

Set the output folder, then start the script:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`MAKEFUN_OUTPUT_DIR` names the folder that receives `entry.txt`. When that variable is unset, `OUTPUT_DIR` is used instead. When neither is set, the script writes under `/output`. The chosen folder is created if it is missing. The character count is printed on stderr, and the script stops if the line is empty or longer than 280 characters.

## What lands in out/entry.txt

With `MAKEFUN_OUTPUT_DIR=out`, the file is `out/entry.txt`. It is encoded as UTF-8. The last byte is the last character of the excuse: the file has no trailing newline.
