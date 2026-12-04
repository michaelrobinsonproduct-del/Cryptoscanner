# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T11:44:44.031733+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47327185362
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 5fc19831df7d40333e11a27669a87372fb07ef63 (atomic ledger/results publication)
**Ledger generation:** 2993 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 593; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10292 | 95.053 | 93.677 | +9.52% | -0.53% | 1.40x | 12.6 | 2026-12-04T11:44:38.237954+00:00 | Not calibrated | MODERATE 63/100 | HIGH 67/100 | Watch | WATCH |
| 2 | STABLE/USD | 0.02342 | 58.400 | 57.903 | +8.18% | +1.29% | 0.41x | 38.4 | 2026-12-04T11:44:38.237954+00:00 | Not calibrated | WEAK 44/100 | EXTREME 87/100 | Do nothing | WATCH |
| 3 | PIEVERSE/USD | 2.7586 | 50.929 | 64.921 | +7.59% | -1.92% | 0.56x | 27.3 | 2026-12-04T11:44:38.237954+00:00 | Not calibrated | WEAK 20/100 | EXTREME 97/100 | Do nothing | WATCH |
| 4 | BASED/USD | 0.04264 | 48.603 | 50.104 | +4.10% | +0.00% | 0.85x | 18.8 | 2026-12-04T11:44:38.237954+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 5 | RIVER/USD | 0.8989 | 42.743 | 56.605 | +6.18% | -1.98% | 0.60x | 42.4 | 2026-12-04T11:44:38.237954+00:00 | Not calibrated | WEAK 11/100 | EXTREME 100/100 | Do nothing | WATCH |
| 6 | XPL/USD | 0.04599 | 31.621 | 36.740 | +0.61% | -0.09% | 0.53x | 2.2 | 2026-12-04T11:44:38.237954+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 93.677 | 0.10292 | -0.53% | 1.40x |
| 2 | PIEVERSE/USD | 64.921 | 2.7586 | -1.92% | 0.56x |
| 3 | STABLE/USD | 57.903 | 0.02342 | +1.29% | 0.41x |
| 4 | RIVER/USD | 56.605 | 0.8989 | -1.98% | 0.60x |
| 5 | BASED/USD | 50.104 | 0.04264 | +0.00% | 0.85x |
| 6 | XPL/USD | 36.740 | 0.04599 | -0.09% | 0.53x |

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

- Persisted scans: 2993; predictions: 27295; observations: 1815682.
- Matured sampled outcomes across 1/6/24/48h: 75117; gap abstentions: 29830. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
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

**Writer:** 47327185362 · **Generation:** 2993 · **Legacy run:** 47327185362
**Main quote time:** 2026-12-04T11:44:44.031733+00:00 · **Legacy report time:** 2026-12-04T11:45:37.569270+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10292 | 95.05 | -0.53% | 1.40x | MODERATE 63/100 | HIGH 67/100 | Watch |
| 2 | STABLE/USD ⭐ | 0.02342 | 58.40 | +1.29% | 0.41x | MODERATE 54/100 | EXTREME 87/100 | Do nothing |
| 3 | PIEVERSE/USD | 2.7586 | 50.93 | -1.92% | 0.56x | WEAK 20/100 | EXTREME 97/100 | Do nothing |
| 4 | BASED/USD | 0.04264 | 48.60 | +0.00% | 0.85x | WEAK 39/100 | VERY_HIGH 80/100 | Watch |
| 5 | RIVER/USD | 0.8989 | 42.74 | -1.98% | 0.60x | WEAK 11/100 | EXTREME 100/100 | Do nothing |
| 6 | XPL/USD ⭐ | 0.04599 | 31.62 | -0.09% | 0.53x | WEAK 31/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STABLE/USD ⭐ | 0.02352 | 77.94 | +0.77% | 2.09x | 3780 | STRONG 89/100 | VERY_HIGH 72/100 | Watch |
| 2 | XPL/USD ⭐ | 0.04586 | 35.24 | +0.28% | 1.02x | 6673 | MODERATE 63/100 | HIGH 67/100 | Watch |

**Same-run overlap:** STABLE/USD, XPL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
