# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T15:22:42.361342+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52324519952
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 58a631d10e15cbb89bc744d2bdd1a9513ff5bfe3 (atomic ledger/results publication)
**Ledger generation:** 5682 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | AKE/USD | 0.00037765 | 63.999 | 60.177 | +6.80% | +0.14% | 1.31x | 32.4 | 2026-12-28T15:22:38.864723+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | VVV/USD | 33.168 | 60.835 | 68.757 | +3.05% | -0.75% | 0.58x | 6.6 | 2026-12-28T15:22:38.864723+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | RIVER/USD | 1.4294 | 60.761 | 57.739 | +7.39% | -0.08% | 1.34x | 39.9 | 2026-12-28T15:22:38.864723+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.10425 | 52.969 | 50.730 | +2.00% | +0.43% | 1.01x | 10.6 | 2026-12-28T15:22:38.864723+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 5 | JTO/USD | 0.1641 | 46.705 | 36.610 | +1.45% | -0.54% | 2.28x | 8.5 | 2026-12-28T15:22:38.864723+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | CAP/USD | 0.102498 | 45.200 | 28.256 | +1.23% | +0.39% | 5.77x | 41.4 | 2026-12-28T15:22:38.864723+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 7 | MON/USD | 0.00896 | 41.181 | 43.957 | +2.05% | -0.33% | 0.89x | 11.2 | 2026-12-28T15:22:38.864723+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 8 | DGAI/USD | 0.71662 | 39.570 | 38.929 | +0.52% | +0.01% | 1.06x | 15.8 | 2026-12-28T15:22:38.864723+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 68.757 | 33.168 | -0.75% | 0.58x |
| 2 | AKE/USD | 60.177 | 0.00037765 | +0.14% | 1.31x |
| 3 | RIVER/USD | 57.739 | 1.4294 | -0.08% | 1.34x |
| 4 | ALGO/USD | 50.730 | 0.10425 | +0.43% | 1.01x |
| 5 | MON/USD | 43.957 | 0.00896 | -0.33% | 0.89x |
| 6 | DGAI/USD | 38.929 | 0.71662 | +0.01% | 1.06x |
| 7 | JTO/USD | 36.610 | 0.1641 | -0.54% | 2.28x |
| 8 | CAP/USD | 28.256 | 0.102498 | +0.39% | 5.77x |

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

- Persisted scans: 5682; predictions: 54524; observations: 3431245.
- Matured sampled outcomes across 1/6/24/48h: 166365; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52324519952 · **Generation:** 5682 · **Legacy run:** 52324519952
**Main quote time:** 2026-12-28T15:22:42.361342+00:00 · **Legacy report time:** 2026-12-28T15:23:18.122384+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD ⭐ | 0.00037765 | 64.00 | +0.14% | 1.31x | MODERATE 67/100 | VERY_HIGH 79/100 | Watch |
| 2 | VVV/USD | 33.168 | 60.84 | -0.75% | 0.58x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 3 | RIVER/USD | 1.4294 | 60.76 | -0.08% | 1.34x | WEAK 35/100 | VERY_HIGH 78/100 | Watch |
| 4 | ALGO/USD ⭐ | 0.10425 | 52.97 | +0.43% | 1.01x | MODERATE 66/100 | HIGH 68/100 | Watch |
| 5 | JTO/USD | 0.1641 | 46.70 | -0.54% | 2.28x | MODERATE 53/100 | VERY_HIGH 73/100 | Watch |
| 6 | CAP/USD ⭐ | 0.102498 | 45.20 | +0.39% | 5.77x | STRONG 73/100 | VERY_HIGH 77/100 | Watch |
| 7 | MON/USD | 0.00896 | 41.18 | -0.33% | 0.89x | WEAK 21/100 | VERY_HIGH 79/100 | Do nothing |
| 8 | DGAI/USD | 0.71662 | 39.57 | +0.01% | 1.06x | WEAK 40/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD ⭐ | 0.00037765 | 72.50 | +0.14% | 1.31x | 3425 | MODERATE 66/100 | EXTREME 89/100 | Do nothing |
| 2 | BLESS/USD | 0.012082 | 69.63 | +2.36% | 6.74x | 1307 | STRONG 75/100 | VERY_HIGH 82/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.10425 | 56.06 | +0.43% | 1.01x | 5307 | STRONG 73/100 | HIGH 62/100 | Watch |
| 4 | CAP/USD ⭐ | 0.101762 | 43.38 | +0.39% | 5.77x | 8229 | STRONG 82/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** AKE/USD, ALGO/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
