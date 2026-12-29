# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T00:57:00.341087+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52420708411
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cd4b34447c715a39864e5c09b273a8f9ba8ab2d2 (atomic ledger/results publication)
**Ledger generation:** 5733 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 69.16 | 63.763 | 55.369 | +0.36% | +0.28% | 1.70x | 4.3 | 2026-12-29T00:56:54.789204+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 2 | VVV/USD | 36.891 | 55.451 | 53.599 | +0.48% | -0.04% | 1.21x | 9.5 | 2026-12-29T00:56:54.789204+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.003517 | 53.310 | 48.229 | +0.66% | +2.15% | 0.44x | 11.4 | 2026-12-29T00:56:54.789204+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.10731 | 48.230 | 40.110 | +0.66% | -0.22% | 1.92x | 11.2 | 2026-12-29T00:56:54.789204+00:00 | Not calibrated | WEAK 39/100 | HIGH 67/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.72465 | 37.132 | 36.415 | +0.91% | +0.07% | 1.03x | 27.4 | 2026-12-29T00:56:54.789204+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 6 | RIVER/USD | 1.4225 | 36.938 | 33.130 | +1.01% | +1.03% | 0.86x | 12.6 | 2026-12-29T00:56:54.789204+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | STRK/USD | 0.05476 | 30.808 | 36.349 | +0.48% | +0.11% | 0.39x | 14.7 | 2026-12-29T00:56:54.789204+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | TRUMP/USD | 0.7698 | 27.635 | 29.206 | +0.35% | -0.36% | 1.02x | 11.7 | 2026-12-29T00:56:54.789204+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 55.369 | 69.16 | +0.28% | 1.70x |
| 2 | VVV/USD | 53.599 | 36.891 | -0.04% | 1.21x |
| 3 | PUMP/USD | 48.229 | 0.003517 | +2.15% | 0.44x |
| 4 | ALGO/USD | 40.110 | 0.10731 | -0.22% | 1.92x |
| 5 | DGAI/USD | 36.415 | 0.72465 | +0.07% | 1.03x |
| 6 | STRK/USD | 36.349 | 0.05476 | +0.11% | 0.39x |
| 7 | RIVER/USD | 33.130 | 1.4225 | +1.03% | 0.86x |
| 8 | TRUMP/USD | 29.206 | 0.7698 | -0.36% | 1.02x |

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

- Persisted scans: 5733; predictions: 54923; observations: 3462087.
- Matured sampled outcomes across 1/6/24/48h: 167646; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52420708411 · **Generation:** 5733 · **Legacy run:** 52420708411
**Main quote time:** 2026-12-29T00:57:00.341087+00:00 · **Legacy report time:** 2026-12-29T00:57:26.388849+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 69.16 | 63.76 | +0.28% | 1.70x | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD | 36.891 | 55.45 | -0.04% | 1.21x | WEAK 38/100 | HIGH 68/100 | Watch |
| 3 | PUMP/USD | 0.003517 | 53.31 | +2.15% | 0.44x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 4 | ALGO/USD | 0.10731 | 48.23 | -0.22% | 1.92x | WEAK 39/100 | HIGH 67/100 | Watch |
| 5 | DGAI/USD ⭐ | 0.72465 | 37.13 | +0.07% | 1.03x | WEAK 44/100 | VERY_HIGH 74/100 | Watch |
| 6 | RIVER/USD | 1.4225 | 36.94 | +1.03% | 0.86x | WEAK 43/100 | VERY_HIGH 73/100 | Watch |
| 7 | STRK/USD | 0.05476 | 30.81 | +0.11% | 0.39x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | TRUMP/USD | 0.7698 | 27.63 | -0.36% | 1.02x | WEAK 19/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 69.12 | 56.40 | +0.28% | 1.70x | 10901 | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 2 | DGAI/USD ⭐ | 0.72391 | 40.26 | +0.07% | 1.03x | 42208 | MODERATE 45/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** HYPE/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
