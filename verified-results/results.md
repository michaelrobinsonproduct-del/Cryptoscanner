# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T07:30:00.949285+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47493896387
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 6602ab94f411d96c41b78c93a4eae6ca82d7ed9b (atomic ledger/results publication)
**Ledger generation:** 3098 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.0891 | 94.969 | 83.159 | +4.82% | +0.11% | 2.12x | 11.2 | 2026-12-05T07:29:54.270539+00:00 | Not calibrated | STRONG 87/100 | HIGH 61/100 | Watch | WATCH |
| 2 | UNI/USD | 3.8496 | 94.142 | 78.082 | +3.52% | +0.21% | 3.03x | 3.1 | 2026-12-05T07:29:54.270539+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | CC/USD | 0.06949 | 90.423 | 82.500 | +7.65% | -0.49% | 2.04x | 10.1 | 2026-12-05T07:29:54.270539+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 4 | TAO/USD | 147.4982 | 85.633 | 72.226 | +2.94% | +0.09% | 2.30x | 6.7 | 2026-12-05T07:29:54.270539+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 5 | TON/USD | 0.723 | 85.608 | 69.913 | +5.24% | +0.14% | 2.83x | 13.9 | 2026-12-05T07:29:54.270539+00:00 | Not calibrated | STRONG 83/100 | HIGH 61/100 | Watch | WATCH |
| 6 | BNB/USD | 442.13 | 85.534 | 73.989 | +2.89% | +0.06% | 2.12x | 2.5 | 2026-12-05T07:29:54.270539+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 7 | VVV/USD | 22.726 | 85.034 | 86.225 | +5.12% | +0.25% | 0.75x | 9.2 | 2026-12-05T07:29:54.270539+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 8 | HBAR/USD | 0.04517 | 76.980 | 71.072 | +2.61% | -0.29% | 1.73x | 4.4 | 2026-12-05T07:29:54.270539+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 9 | AAVE/USD | 77.73 | 72.821 | 56.788 | +0.74% | +0.21% | 2.80x | 6.4 | 2026-12-05T07:29:54.270539+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | PUMP/USD | 0.00231 | 72.487 | 80.984 | +4.90% | -0.17% | 0.24x | 13.0 | 2026-12-05T07:29:54.270539+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | TIA/USD | 0.2378 | 71.089 | 52.274 | +2.19% | +0.76% | 4.77x | 4.2 | 2026-12-05T07:29:54.270539+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | XRP/USD | 0.74704 | 65.924 | 65.546 | +1.59% | +0.06% | 1.01x | 1.2 | 2026-12-05T07:29:54.270539+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 86.225 | 22.726 | +0.25% | 0.75x |
| 2 | ENA/USD | 83.159 | 0.0891 | +0.11% | 2.12x |
| 3 | CC/USD | 82.500 | 0.06949 | -0.49% | 2.04x |
| 4 | PUMP/USD | 80.984 | 0.00231 | -0.17% | 0.24x |
| 5 | UNI/USD | 78.082 | 3.8496 | +0.21% | 3.03x |
| 6 | BNB/USD | 73.989 | 442.13 | +0.06% | 2.12x |
| 7 | TAO/USD | 72.226 | 147.4982 | +0.09% | 2.30x |
| 8 | HBAR/USD | 71.072 | 0.04517 | -0.29% | 1.73x |
| 9 | TON/USD | 69.913 | 0.723 | +0.14% | 2.83x |
| 10 | XRP/USD | 65.546 | 0.74704 | +0.06% | 1.01x |
| 11 | AAVE/USD | 56.788 | 77.73 | +0.21% | 2.80x |
| 12 | TIA/USD | 52.274 | 0.2378 | +0.76% | 4.77x |

The baseline ordering is over this same confirmed WATCH pool, not an independent full-market baseline scan.
The separate legacy-inspired scanner publishes its own WATCH signals in a later, read-only GitHub artifact linked by this paper run ID.

**30%+ in 48h probability:** NOT CALIBRATED. The separate signal-confidence index (0–100) expresses current setup strength, NOT odds of a gain. Risk varies by spread, momentum and volume; every candidate remains speculative. The action is a research consideration, not an executed or authorized trade. A more substantial entry requires independently qualified held-out calibration.

## Learning and coverage

| Forward horizon | Evidence status | Verified matured / hits |
|---|---|---|
| 1h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 6h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 24h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 48h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |

- Persisted scans: 3098; predictions: 28175; observations: 1878832.
- Matured sampled outcomes across 1/6/24/48h: 77776; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47493896387 · **Generation:** 3098 · **Legacy run:** 47493896387
**Main quote time:** 2026-12-05T07:30:00.949285+00:00 · **Legacy report time:** 2026-12-05T07:30:24.886778+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD | 0.0891 | 94.97 | +0.11% | 2.12x | STRONG 87/100 | HIGH 61/100 | Watch |
| 2 | UNI/USD | 3.8496 | 94.14 | +0.21% | 3.03x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | CC/USD ⭐ | 0.06949 | 90.42 | -0.49% | 2.04x | STRONG 80/100 | HIGH 67/100 | Watch |
| 4 | TAO/USD ⭐ | 147.4982 | 85.63 | +0.09% | 2.30x | STRONG 98/100 | HIGH 55/100 | Watch |
| 5 | TON/USD ⭐ | 0.723 | 85.61 | +0.14% | 2.83x | STRONG 93/100 | HIGH 61/100 | Watch |
| 6 | BNB/USD ⭐ | 442.13 | 85.53 | +0.06% | 2.12x | STRONG 98/100 | HIGH 55/100 | Watch |
| 7 | VVV/USD | 22.726 | 85.03 | +0.25% | 0.75x | STRONG 73/100 | HIGH 62/100 | Watch |
| 8 | HBAR/USD | 0.04517 | 76.98 | -0.29% | 1.73x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 9 | AAVE/USD | 77.73 | 72.82 | +0.21% | 2.80x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 10 | PUMP/USD ⭐ | 0.00231 | 72.49 | -0.17% | 0.24x | MODERATE 46/100 | VERY_HIGH 82/100 | Watch |
| 11 | TIA/USD | 0.2378 | 71.09 | +0.76% | 4.77x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 12 | XRP/USD | 0.74704 | 65.92 | +0.06% | 1.01x | MODERATE 58/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.00231 | 94.11 | +0.74% | 5.54x | 10090 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | USELESS/USD | 0.07206 | 87.20 | +1.07% | 4.62x | 6180 | STRONG 94/100 | HIGH 61/100 | Consider small entry |
| 3 | NIGHT/USD | 0.04706 | 86.51 | +0.84% | 1.83x | 39821 | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 4 | TAO/USD ⭐ | 147.8661 | 85.25 | +0.29% | 2.05x | 27853 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | TON/USD ⭐ | 0.723 | 85.12 | +0.56% | 2.84x | 6960 | STRONG 98/100 | HIGH 67/100 | Consider small entry |
| 6 | FIL/USD | 0.4121 | 84.95 | +0.29% | 29.79x | 13796 | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 7 | CC/USD ⭐ | 0.06949 | 83.49 | +0.17% | 2.21x | 9086 | STRONG 97/100 | HIGH 55/100 | Watch |
| 8 | BNB/USD ⭐ | 442.59 | 82.18 | +0.44% | 1.82x | 19567 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 9 | TRUMP/USD | 0.7491 | 81.37 | +0.55% | 2.07x | 6793 | STRONG 86/100 | HIGH 67/100 | Consider small entry |
| 10 | MON/USD | 0.00806 | 77.97 | +0.63% | 1.11x | 8545 | MODERATE 64/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** CC/USD, TAO/USD, TON/USD, BNB/USD, PUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
