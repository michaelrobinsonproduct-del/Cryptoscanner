# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T15:42:40.519942+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52328142816
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 10bb84a9f165e84e6c5e91856f2d3641cc173455 (atomic ledger/results publication)
**Ledger generation:** 5684 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 33.607 | 105.582 | 82.960 | +4.41% | +1.52% | 6.74x | 1.8 | 2026-12-28T15:42:37.124171+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | RIVER/USD | 1.4675 | 91.821 | 67.966 | +10.26% | +1.77% | 3.39x | 19.8 | 2026-12-28T15:42:37.124171+00:00 | Not calibrated | STRONG 96/100 | HIGH 66/100 | Consider small entry | WATCH |
| 3 | JTO/USD | 0.16635 | 58.611 | 45.820 | +2.84% | +1.00% | 1.78x | 9.6 | 2026-12-28T15:42:37.124171+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 4 | AKE/USD | 0.00037464 | 56.529 | 63.959 | +5.95% | -0.60% | 0.55x | 18.2 | 2026-12-28T15:42:37.124171+00:00 | Not calibrated | WEAK 28/100 | EXTREME 94/100 | Do nothing | WATCH |
| 5 | MON/USD | 0.009 | 56.070 | 41.701 | +2.51% | +0.45% | 2.21x | 22.2 | 2026-12-28T15:42:37.124171+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | CAP/USD | 0.102011 | 47.767 | 31.326 | +0.75% | +4.04% | 0.62x | 28.9 | 2026-12-28T15:42:37.124171+00:00 | Not calibrated | WEAK 44/100 | EXTREME 92/100 | Do nothing | WATCH |
| 7 | ALGO/USD | 0.1036 | 40.809 | 48.169 | +1.36% | -0.56% | 0.54x | 6.8 | 2026-12-28T15:42:37.124171+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | USELESS/USD | 0.11401 | 39.710 | 37.599 | +0.63% | +0.73% | 0.85x | 14.9 | 2026-12-28T15:42:37.124171+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 9 | DGAI/USD | 0.71946 | 36.148 | 33.686 | +0.92% | +0.34% | 1.08x | 32.0 | 2026-12-28T15:42:37.124171+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 82.960 | 33.607 | +1.52% | 6.74x |
| 2 | RIVER/USD | 67.966 | 1.4675 | +1.77% | 3.39x |
| 3 | AKE/USD | 63.959 | 0.00037464 | -0.60% | 0.55x |
| 4 | ALGO/USD | 48.169 | 0.1036 | -0.56% | 0.54x |
| 5 | JTO/USD | 45.820 | 0.16635 | +1.00% | 1.78x |
| 6 | MON/USD | 41.701 | 0.009 | +0.45% | 2.21x |
| 7 | USELESS/USD | 37.599 | 0.11401 | +0.73% | 0.85x |
| 8 | DGAI/USD | 33.686 | 0.71946 | +0.34% | 1.08x |
| 9 | CAP/USD | 31.326 | 0.102011 | +4.04% | 0.62x |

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

- Persisted scans: 5684; predictions: 54541; observations: 3432455.
- Matured sampled outcomes across 1/6/24/48h: 166407; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 52328142816 · **Generation:** 5684 · **Legacy run:** 52328142816
**Main quote time:** 2026-12-28T15:42:40.519942+00:00 · **Legacy report time:** 2026-12-28T15:43:15.083310+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 33.607 | 105.58 | +1.52% | 6.74x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | RIVER/USD ⭐ | 1.4675 | 91.82 | +1.77% | 3.39x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 3 | JTO/USD ⭐ | 0.16635 | 58.61 | +1.00% | 1.78x | STRONG 84/100 | HIGH 67/100 | Consider small entry |
| 4 | AKE/USD | 0.00037464 | 56.53 | -0.60% | 0.55x | WEAK 28/100 | EXTREME 94/100 | Do nothing |
| 5 | MON/USD ⭐ | 0.009 | 56.07 | +0.45% | 2.21x | STRONG 83/100 | VERY_HIGH 72/100 | Watch |
| 6 | CAP/USD | 0.102011 | 47.77 | +4.04% | 0.62x | WEAK 44/100 | EXTREME 92/100 | Do nothing |
| 7 | ALGO/USD | 0.1036 | 40.81 | -0.56% | 0.54x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | USELESS/USD | 0.11401 | 39.71 | +0.73% | 0.85x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 9 | DGAI/USD ⭐ | 0.71946 | 36.15 | +0.34% | 1.08x | MODERATE 53/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 33.633 | 96.37 | +1.52% | 6.74x | 7123 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | RIVER/USD ⭐ | 1.4643 | 85.04 | +1.77% | 3.39x | 3391 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 3 | MON/USD ⭐ | 0.009 | 61.43 | +0.45% | 2.21x | 3736 | STRONG 91/100 | HIGH 66/100 | Consider small entry |
| 4 | JTO/USD ⭐ | 0.16635 | 48.44 | +1.00% | 1.78x | 931 | STRONG 74/100 | VERY_HIGH 73/100 | Watch |
| 5 | DGAI/USD ⭐ | 0.7185 | 40.68 | +0.34% | 1.08x | 42115 | MODERATE 60/100 | HIGH 68/100 | Watch |

**Same-run overlap:** VVV/USD, RIVER/USD, JTO/USD, MON/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
