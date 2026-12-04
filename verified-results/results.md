# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T16:29:25.146032+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47375596536
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 5bee96efe36cf2dd971ecc16e136676bb46581e7 (atomic ledger/results publication)
**Ledger generation:** 3020 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 600; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDC/USD | 0.02599 | 86.377 | 81.118 | +8.29% | +0.15% | 1.45x | 11.6 | 2026-12-04T16:29:20.979557+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.09634 | 76.443 | 67.979 | +2.52% | +0.24% | 1.73x | 9.4 | 2026-12-04T16:29:20.979557+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | PAXG/USD | 3730.41 | 68.793 | 53.434 | +0.59% | +0.07% | 2.58x | 0.0 | 2026-12-04T16:29:20.979557+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 4 | STABLE/USD | 0.02278 | 68.082 | 55.724 | +5.22% | +0.35% | 2.06x | 26.4 | 2026-12-04T16:29:20.979557+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | XAUT/USD | 3734.8 | 66.006 | 50.390 | +0.74% | +0.12% | 6.11x | 0.3 | 2026-12-04T16:29:20.979557+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ARB/USD | 0.121 | 54.391 | 38.974 | +0.83% | +0.08% | 3.71x | 16.5 | 2026-12-04T16:29:20.979557+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 7 | MEGA/USD | 0.03735 | 37.278 | 34.263 | +1.41% | +0.16% | 1.22x | 13.4 | 2026-12-04T16:29:20.979557+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 80/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDC/USD | 81.118 | 0.02599 | +0.15% | 1.45x |
| 2 | ALGO/USD | 67.979 | 0.09634 | +0.24% | 1.73x |
| 3 | STABLE/USD | 55.724 | 0.02278 | +0.35% | 2.06x |
| 4 | PAXG/USD | 53.434 | 3730.41 | +0.07% | 2.58x |
| 5 | XAUT/USD | 50.390 | 3734.8 | +0.12% | 6.11x |
| 6 | ARB/USD | 38.974 | 0.121 | +0.08% | 3.71x |
| 7 | MEGA/USD | 34.263 | 0.03735 | +0.16% | 1.22x |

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

- Persisted scans: 3020; predictions: 27494; observations: 1831757.
- Matured sampled outcomes across 1/6/24/48h: 75725; gap abstentions: 30162. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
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

**Writer:** 47375596536 · **Generation:** 3020 · **Legacy run:** 47375596536
**Main quote time:** 2026-12-04T16:29:25.146032+00:00 · **Legacy report time:** 2026-12-04T16:29:49.275585+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD ⭐ | 0.02599 | 86.38 | +0.15% | 1.45x | STRONG 83/100 | HIGH 61/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.09634 | 76.44 | +0.24% | 1.73x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 3 | PAXG/USD ⭐ | 3730.41 | 68.79 | +0.07% | 2.58x | STRONG 89/100 | HIGH 55/100 | Watch |
| 4 | STABLE/USD | 0.02278 | 68.08 | +0.35% | 2.06x | STRONG 79/100 | VERY_HIGH 72/100 | Watch |
| 5 | XAUT/USD ⭐ | 3734.8 | 66.01 | +0.12% | 6.11x | STRONG 88/100 | HIGH 55/100 | Watch |
| 6 | ARB/USD ⭐ | 0.121 | 54.39 | +0.08% | 3.71x | STRONG 77/100 | HIGH 61/100 | Watch |
| 7 | MEGA/USD ⭐ | 0.03735 | 37.28 | +0.16% | 1.22x | MODERATE 49/100 | VERY_HIGH 80/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD ⭐ | 0.02599 | 79.40 | +0.15% | 1.45x | 8168 | STRONG 85/100 | HIGH 55/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.09623 | 69.48 | +0.24% | 1.73x | 34030 | STRONG 85/100 | HIGH 61/100 | Consider small entry |
| 3 | XAUT/USD ⭐ | 3734.8 | 62.42 | +0.12% | 6.11x | 5052 | STRONG 86/100 | HIGH 55/100 | Watch |
| 4 | PAXG/USD ⭐ | 3728.87 | 61.38 | +0.07% | 2.58x | 5508 | STRONG 86/100 | HIGH 55/100 | Watch |
| 5 | ARB/USD ⭐ | 0.121 | 47.09 | +0.08% | 3.71x | 2848 | STRONG 79/100 | HIGH 55/100 | Watch |
| 6 | ASTER/USD | 0.40255 | 30.71 | +0.09% | 1.55x | 6979 | MODERATE 45/100 | HIGH 61/100 | Watch |
| 7 | MEGA/USD ⭐ | 0.03735 | 29.02 | +0.16% | 1.22x | 1208 | MODERATE 45/100 | VERY_HIGH 80/100 | Watch |

**Same-run overlap:** XDC/USD, ALGO/USD, PAXG/USD, XAUT/USD, ARB/USD, MEGA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
