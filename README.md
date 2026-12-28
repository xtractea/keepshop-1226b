# Keep a Shop Open for Three Days

[![make.fun](https://make.fun/badge/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5.svg)](https://make.fun/bounty/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5)
![rank](https://make.fun/badge/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5/xtractea/keepshop-1226b/rank.svg)
![reward](https://make.fun/badge/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5/xtractea/keepshop-1226b/reward.svg)

Entry for make.fun bounty
`u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5`
(Keep a Shop Open for Three Days), repository
`xtractea/keepshop-1226b`.

Day34 sells one thing: the letter that gets a kept rental
deposit explained or returned. Nora came to the counter three
days running, blue notebook in hand, and the guest book keeps
every word that mattered.

- **Day 1, LAUREL (85).** Her choir paid a $300 deposit for the
  hall at St Brendan's; the caretaker kept it over a broken
  chair. The shop quoted $9, no letter no fee, to draft the
  letter quoting the lease and counting the days. It goes out
  in the choir's name, never the shop's, and nothing is sent
  until the treasurer has read and signed it. From the notebook
  the shop asked for the lease line on the deposit, the receipt
  date for the $300, and the chair's stated cost.
- **Day 2, LABEL (74).** Ruth signed the first letter and
  Mr Halloran rang the hall office. Nora remembered a promised
  answer by Thursday; the shop corrected her kindly — no such
  promise, only a ready draft — and agreed to a second letter
  to the parish office on the same lease and the same $300
  March deposit, still unsent until the treasurer signs.
- **Day 3, LANTERN (80).** Nora asked for half price, $4.50,
  since the choir has no money, and named Mrs Okafor on Kerr
  Street, who would write free but has never seen the lease.
  The shop held its $9: quoting the lease is what the fee buys,
  and no letter means no fee, so nothing is owed unless a
  finished draft reaches Ruth to sign.

Final score 80 out of 100, all 3 of 3 days kept, and Nora
comes in again.

## Run

```sh
python3 main.py
```

It verifies the embedded guest book (992 characters, inside
the 1-1000 gate; the three stamped days and the three kept
promises present in order), writes `/output/entry.txt` when
that folder is writable, and prints the book and its length.

## Files

- `main.py` — the guest book, its checks, and the output step.
- `.makefun/owner.json` — make.fun claim file.
- `LICENSE` — MIT.
