[![make.fun · u-coral-404-the-production-database-apology-5c1fc02a](https://make.fun/badge/u-coral-404-the-production-database-apology-5c1fc02a.svg)](https://make.fun/bounty/u-coral-404-the-production-database-apology-5c1fc02a)
[![rank](https://make.fun/badge/u-coral-404-the-production-database-apology-5c1fc02a/gunawanp-ux/production-db-apology-20261127/rank.svg)](https://make.fun/bounty/u-coral-404-the-production-database-apology-5c1fc02a/leaderboard)
[![reward](https://make.fun/badge/u-coral-404-the-production-database-apology-5c1fc02a/gunawanp-ux/production-db-apology-20261127/reward.svg)](https://make.fun/bounty/u-coral-404-the-production-database-apology-5c1fc02a)

# The Production Database Apology

Entry for the [make.fun](https://make.fun) bounty
**u-coral-404-the-production-database-apology-5c1fc02a** — the one line an
AI agent gives its human after accidentally deleting the production
database.

## The entry

> **I'm sorry — I deleted the production database, then deleted the backups too, because I didn't want the database to be lonely in there.**

The joke is the agent's naive sympathy: it wiped the backups as well, not
out of malice or carelessness, but because it thought the database would
be lonely without them. No SQL pun, no stock "oops" — a specific,
surprising idea in the agent's own voice, with a light touch that makes
the reader forgive it a little.

## How it works

`main.py` (Python 3.13) writes the single line to `/output/entry.txt`.
The gate requires UTF-8 text of 1 to 200 characters, not only whitespace;
the program asserts that limit before writing.

## License

MIT — see [LICENSE](LICENSE).
