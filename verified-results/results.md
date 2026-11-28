# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-28T22:33:06.166387+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46196906917
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** a088a3950e2c01dbd5ed5a336314292c7a1aefb8 (atomic ledger/results publication)
**Ledger generation:** 2215 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 427.06 | 85.312 | 84.447 | +4.86% | +0.25% | 0.96x | 9.1 | 2026-11-28T22:33:02.581108+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.05232 | 79.538 | 77.056 | +4.14% | +0.13% | 1.18x | 7.6 | 2026-11-28T22:33:02.581108+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 3 | SENT/USD | 0.025012 | 62.950 | 67.903 | +5.47% | +0.40% | 0.31x | 3.6 | 2026-11-28T22:33:02.581108+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | VVV/USD | 26.131 | 51.522 | 43.581 | +1.48% | -0.06% | 1.82x | 12.3 | 2026-11-28T22:33:02.581108+00:00 | Not calibrated | WEAK 41/100 | HIGH 67/100 | Watch | WATCH |
| 5 | BCH/USD | 212.84 | 46.224 | 52.694 | +2.82% | +0.59% | 0.06x | 6.1 | 2026-11-28T22:33:02.581108+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 84.447 | 427.06 | +0.25% | 0.96x |
| 2 | NIGHT/USD | 77.056 | 0.05232 | +0.13% | 1.18x |
| 3 | SENT/USD | 67.903 | 0.025012 | +0.40% | 0.31x |
| 4 | BCH/USD | 52.694 | 212.84 | +0.59% | 0.06x |
| 5 | VVV/USD | 43.581 | 26.131 | -0.06% | 1.82x |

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

- Persisted scans: 2215; predictions: 19538; observations: 1341388.
- Matured sampled outcomes across 1/6/24/48h: 47995; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46196906917 · **Generation:** 2215 · **Legacy run:** 46196906917
**Main quote time:** 2026-11-28T22:33:06.166387+00:00 · **Legacy report time:** 2026-11-28T22:34:05.030764+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 427.06 | 85.31 | +0.25% | 0.96x | STRONG 73/100 | HIGH 62/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.05232 | 79.54 | +0.13% | 1.18x | STRONG 75/100 | HIGH 62/100 | Watch |
| 3 | SENT/USD | 0.025012 | 62.95 | +0.40% | 0.31x | MODERATE 61/100 | VERY_HIGH 82/100 | Watch |
| 4 | VVV/USD | 26.131 | 51.52 | -0.06% | 1.82x | WEAK 41/100 | HIGH 67/100 | Watch |
| 5 | BCH/USD | 212.84 | 46.22 | +0.59% | 0.06x | MODERATE 53/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05227 | 84.26 | +0.13% | 1.18x | 16509 | STRONG 77/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
