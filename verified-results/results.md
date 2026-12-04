# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T08:19:30.752479+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47295815471
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** f76b26c21aff1b9f29de40d7aa641c7f1a103f39 (atomic ledger/results publication)
**Ledger generation:** 2973 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09863 | 87.826 | 73.993 | +4.96% | -0.23% | 5.15x | 31.4 | 2026-12-04T08:19:27.033055+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | CAP/USD | 0.091285 | 45.061 | 32.224 | +1.38% | +0.70% | 1.94x | 20.3 | 2026-12-04T08:19:27.033055+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | SPACE/USD | 0.006137 | 38.365 | 22.695 | +0.36% | +0.89% | 2.12x | 22.8 | 2026-12-04T08:19:27.033055+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | STABLE/USD | 0.02209 | 23.004 | 30.180 | +2.03% | -1.33% | 0.95x | 31.7 | 2026-12-04T08:19:27.033055+00:00 | Not calibrated | WEAK 7/100 | EXTREME 89/100 | Do nothing | WATCH |
| 5 | CT/USD | 0.1423 | 14.260 | 16.709 | +0.35% | -1.58% | 1.54x | 35.3 | 2026-12-04T08:19:27.033055+00:00 | Not calibrated | WEAK 12/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | TRIA/USD | 0.00252 | 10.057 | 13.915 | +0.44% | +0.40% | 0.42x | 39.7 | 2026-12-04T08:19:27.033055+00:00 | Not calibrated | WEAK 20/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 73.993 | 0.09863 | -0.23% | 5.15x |
| 2 | CAP/USD | 32.224 | 0.091285 | +0.70% | 1.94x |
| 3 | STABLE/USD | 30.180 | 0.02209 | -1.33% | 0.95x |
| 4 | SPACE/USD | 22.695 | 0.006137 | +0.89% | 2.12x |
| 5 | CT/USD | 16.709 | 0.1423 | -1.58% | 1.54x |
| 6 | TRIA/USD | 13.915 | 0.00252 | +0.40% | 0.42x |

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

- Persisted scans: 2973; predictions: 27148; observations: 1803518.
- Matured sampled outcomes across 1/6/24/48h: 74749; gap abstentions: 29641. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 405 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47295815471 · **Generation:** 2973 · **Legacy run:** 47295815471
**Main quote time:** 2026-12-04T08:19:30.752479+00:00 · **Legacy report time:** 2026-12-04T08:20:23.890024+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09863 | 87.83 | -0.23% | 5.15x | STRONG 74/100 | VERY_HIGH 73/100 | Watch |
| 2 | CAP/USD ⭐ | 0.091285 | 45.06 | +0.70% | 1.94x | MODERATE 68/100 | VERY_HIGH 72/100 | Watch |
| 3 | SPACE/USD | 0.006137 | 38.37 | +0.89% | 2.12x | MODERATE 64/100 | VERY_HIGH 79/100 | Watch |
| 4 | STABLE/USD ⭐ | 0.02209 | 23.00 | -1.33% | 0.95x | WEAK 17/100 | EXTREME 89/100 | Do nothing |
| 5 | CT/USD | 0.1423 | 14.26 | -1.58% | 1.54x | WEAK 12/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | TRIA/USD | 0.00252 | 10.06 | +0.40% | 0.42x | WEAK 20/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09871 | 94.01 | +0.34% | 7.29x | 53024 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | STABLE/USD ⭐ | 0.02205 | 48.48 | +0.23% | 1.63x | 3026 | MODERATE 64/100 | VERY_HIGH 82/100 | Watch |
| 3 | CAP/USD ⭐ | 0.091008 | 48.01 | +1.19% | 17.82x | 7381 | STRONG 74/100 | VERY_HIGH 82/100 | Watch |

**Same-run overlap:** ALGO/USD, CAP/USD, STABLE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
