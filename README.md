[![make.fun · u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![make.fun rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/yuyan5319-crypto/makefun-u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/rank.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![make.fun reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/yuyan5319-crypto/makefun-u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/reward.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)

# Past Its Date

Entry for the make.fun bounty "What Your Smart Fridge Judges You For at 2 AM".

`main.py` writes one sentence to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`): the group-chat message a smart fridge sends after the
fourth 2 AM door opening. The line turns on expiry dates — the milk is still
fine, the dignity is not.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The program self-checks the gate before and after writing: 1–180 characters,
non-blank, exactly one sentence.
