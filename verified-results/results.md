# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T17:56:04.499830+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47391146108
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 5f4df1dbc03c356d8f2457b143781868a5268dcd (atomic ledger/results publication)
**Ledger generation:** 3027 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 600; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDC/USD | 0.02582 | 78.702 | 76.986 | +7.58% | -0.23% | 1.29x | 19.4 | 2026-12-04T17:56:01.031869+00:00 | Not calibrated | WEAK 44/100 | HIGH 67/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.09636 | 65.676 | 69.169 | +2.54% | +0.83% | 0.24x | 7.3 | 2026-12-04T17:56:01.031869+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | PIEVERSE/USD | 2.7968 | 64.760 | 71.165 | +9.08% | +0.40% | 0.16x | 13.9 | 2026-12-04T17:56:01.031869+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | FIGHT/USD | 0.0209 | 60.002 | 60.086 | +4.34% | +0.82% | 0.58x | 9.6 | 2026-12-04T17:56:01.031869+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 5 | ARB/USD | 0.122 | 58.221 | 48.888 | +1.67% | +0.91% | 1.48x | 8.2 | 2026-12-04T17:56:01.031869+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 6 | MEGA/USD | 0.03797 | 49.609 | 46.213 | +3.10% | +0.99% | 0.85x | 13.2 | 2026-12-04T17:56:01.031869+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 7 | PAXG/USD | 3736.16 | 48.976 | 53.069 | +0.74% | +0.01% | 0.58x | 1.0 | 2026-12-04T17:56:01.031869+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XAUT/USD | 3738.9 | 48.156 | 49.809 | +0.86% | +0.03% | 0.82x | 0.3 | 2026-12-04T17:56:01.031869+00:00 | Not calibrated | WEAK 44/100 | HIGH 62/100 | Watch | WATCH |
| 9 | WIF/USD | 0.1355 | 26.479 | 30.626 | +0.37% | +0.15% | 0.51x | 7.4 | 2026-12-04T17:56:01.031869+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 75/100 | Do nothing | WATCH |
| 10 | STABLE/USD | 0.02221 | 26.083 | 32.361 | +2.59% | +0.54% | 0.10x | 36.1 | 2026-12-04T17:56:01.031869+00:00 | Not calibrated | WEAK 28/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDC/USD | 76.986 | 0.02582 | -0.23% | 1.29x |
| 2 | PIEVERSE/USD | 71.165 | 2.7968 | +0.40% | 0.16x |
| 3 | ALGO/USD | 69.169 | 0.09636 | +0.83% | 0.24x |
| 4 | FIGHT/USD | 60.086 | 0.0209 | +0.82% | 0.58x |
| 5 | PAXG/USD | 53.069 | 3736.16 | +0.01% | 0.58x |
| 6 | XAUT/USD | 49.809 | 3738.9 | +0.03% | 0.82x |
| 7 | ARB/USD | 48.888 | 0.122 | +0.91% | 1.48x |
| 8 | MEGA/USD | 46.213 | 0.03797 | +0.99% | 0.85x |
| 9 | STABLE/USD | 32.361 | 0.02221 | +0.54% | 0.10x |
| 10 | WIF/USD | 30.626 | 0.1355 | +0.15% | 0.51x |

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

- Persisted scans: 3027; predictions: 27557; observations: 1835957.
- Matured sampled outcomes across 1/6/24/48h: 75946; gap abstentions: 30258. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47391146108 · **Generation:** 3027 · **Legacy run:** 47391146108
**Main quote time:** 2026-12-04T17:56:04.499830+00:00 · **Legacy report time:** 2026-12-04T17:56:36.342045+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD | 0.02582 | 78.70 | -0.23% | 1.29x | WEAK 44/100 | HIGH 67/100 | Watch |
| 2 | ALGO/USD | 0.09636 | 65.68 | +0.83% | 0.24x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 3 | PIEVERSE/USD | 2.7968 | 64.76 | +0.40% | 0.16x | MODERATE 57/100 | VERY_HIGH 81/100 | Watch |
| 4 | FIGHT/USD | 0.0209 | 60.00 | +0.82% | 0.58x | MODERATE 60/100 | VERY_HIGH 75/100 | Watch |
| 5 | ARB/USD ⭐ | 0.122 | 58.22 | +0.91% | 1.48x | STRONG 84/100 | HIGH 55/100 | Watch |
| 6 | MEGA/USD | 0.03797 | 49.61 | +0.99% | 0.85x | MODERATE 50/100 | VERY_HIGH 80/100 | Watch |
| 7 | PAXG/USD | 3736.16 | 48.98 | +0.01% | 0.58x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 8 | XAUT/USD | 3738.9 | 48.16 | +0.03% | 0.82x | WEAK 44/100 | HIGH 62/100 | Watch |
| 9 | WIF/USD | 0.1355 | 26.48 | +0.15% | 0.51x | WEAK 33/100 | VERY_HIGH 75/100 | Do nothing |
| 10 | STABLE/USD | 0.02221 | 26.08 | +0.54% | 0.10x | WEAK 28/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ARB/USD ⭐ | 0.1215 | 48.45 | +0.91% | 1.48x | 2889 | STRONG 74/100 | HIGH 61/100 | Watch |

**Same-run overlap:** ARB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
