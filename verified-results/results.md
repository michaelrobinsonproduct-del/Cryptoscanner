# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T08:25:00.003705+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52710602779
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 793e487faca7101619245a1544b266a1d2a98608 (atomic ledger/results publication)
**Ledger generation:** 5917 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09923 | 100.067 | 98.489 | +10.77% | +0.43% | 0.94x | 3.0 | 2026-12-30T08:24:53.844103+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ZEC/USD | 953.88 | 95.052 | 96.904 | +10.30% | +0.24% | 0.69x | 6.2 | 2026-12-30T08:24:53.844103+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | STRK/USD | 0.0653 | 94.493 | 87.865 | +11.28% | +1.85% | 0.74x | 13.8 | 2026-12-30T08:24:53.844103+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04462 | 93.376 | 92.863 | +9.34% | -0.27% | 1.19x | 6.7 | 2026-12-30T08:24:53.844103+00:00 | Not calibrated | MODERATE 57/100 | HIGH 68/100 | Watch | WATCH |
| 5 | PENGU/USD | 0.003667 | 92.088 | 94.939 | +11.90% | +0.52% | 0.45x | 2.7 | 2026-12-30T08:24:53.844103+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.3854 | 89.791 | 83.744 | +4.65% | +1.07% | 1.07x | 7.6 | 2026-12-30T08:24:53.844103+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 7 | DASH/USD | 32.46 | 88.813 | 83.769 | +11.15% | +0.31% | 1.35x | 6.2 | 2026-12-30T08:24:53.844103+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SOL/USD | 60.19 | 80.425 | 64.675 | +1.50% | +0.15% | 2.73x | 1.7 | 2026-12-30T08:24:53.844103+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 9 | UNI/USD | 4.6347 | 79.281 | 66.241 | +2.69% | +0.41% | 2.10x | 6.5 | 2026-12-30T08:24:53.844103+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | ENA/USD | 0.1225 | 76.585 | 66.532 | +4.88% | +0.74% | 1.63x | 8.2 | 2026-12-30T08:24:53.844103+00:00 | Not calibrated | STRONG 83/100 | HIGH 60/100 | Consider small entry | WATCH |
| 11 | XRP/USD | 0.75653 | 76.579 | 61.386 | +0.92% | +0.04% | 2.50x | 0.1 | 2026-12-30T08:24:53.844103+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 12 | ETH/USD | 1575.07 | 70.318 | 72.113 | +2.53% | +0.08% | 0.78x | 1.2 | 2026-12-30T08:24:53.844103+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 98.489 | 0.09923 | +0.43% | 0.94x |
| 2 | ZEC/USD | 96.904 | 953.88 | +0.24% | 0.69x |
| 3 | PENGU/USD | 94.939 | 0.003667 | +0.52% | 0.45x |
| 4 | NIGHT/USD | 92.863 | 0.04462 | -0.27% | 1.19x |
| 5 | STRK/USD | 87.865 | 0.0653 | +1.85% | 0.74x |
| 6 | DASH/USD | 83.769 | 32.46 | +0.31% | 1.35x |
| 7 | NEAR/USD | 83.744 | 2.3854 | +1.07% | 1.07x |
| 8 | ETH/USD | 72.113 | 1575.07 | +0.08% | 0.78x |
| 9 | ENA/USD | 66.532 | 0.1225 | +0.74% | 1.63x |
| 10 | UNI/USD | 66.241 | 4.6347 | +0.41% | 2.10x |
| 11 | SOL/USD | 64.675 | 60.19 | +0.15% | 2.73x |
| 12 | XRP/USD | 61.386 | 0.75653 | +0.04% | 2.50x |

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

- Persisted scans: 5917; predictions: 57034; observations: 3573346.
- Matured sampled outcomes across 1/6/24/48h: 173843; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1168 (sampled only; not a success-rate estimate).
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

**Writer:** 52710602779 · **Generation:** 5917 · **Legacy run:** 52710602779
**Main quote time:** 2026-12-30T08:25:00.003705+00:00 · **Legacy report time:** 2026-12-30T08:25:52.629459+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09923 | 100.07 | +0.43% | 0.94x | STRONG 90/100 | HIGH 62/100 | Watch |
| 2 | ZEC/USD | 953.88 | 95.05 | +0.24% | 0.69x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 3 | STRK/USD | 0.0653 | 94.49 | +1.85% | 0.74x | STRONG 72/100 | VERY_HIGH 76/100 | Watch |
| 4 | NIGHT/USD | 0.04462 | 93.38 | -0.27% | 1.19x | MODERATE 57/100 | HIGH 68/100 | Watch |
| 5 | PENGU/USD | 0.003667 | 92.09 | +0.52% | 0.45x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 6 | NEAR/USD ⭐ | 2.3854 | 89.79 | +1.07% | 1.07x | STRONG 90/100 | HIGH 62/100 | Watch |
| 7 | DASH/USD | 32.46 | 88.81 | +0.31% | 1.35x | STRONG 89/100 | HIGH 55/100 | Watch |
| 8 | SOL/USD | 60.19 | 80.42 | +0.15% | 2.73x | STRONG 85/100 | HIGH 55/100 | Watch |
| 9 | UNI/USD | 4.6347 | 79.28 | +0.41% | 2.10x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 10 | ENA/USD ⭐ | 0.1225 | 76.58 | +0.74% | 1.63x | STRONG 93/100 | HIGH 60/100 | Consider small entry |
| 11 | XRP/USD | 0.75653 | 76.58 | +0.04% | 2.50x | STRONG 83/100 | HIGH 55/100 | Watch |
| 12 | ETH/USD | 1575.07 | 70.32 | +0.08% | 0.78x | MODERATE 55/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09928 | 100.00 | +0.85% | 1.02x | 18189 | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.383 | 88.74 | +1.20% | 1.03x | 17894 | STRONG 89/100 | HIGH 62/100 | Watch |
| 3 | ENA/USD ⭐ | 0.1224 | 83.73 | +0.66% | 2.97x | 3261 | STRONG 100/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** CC/USD, NEAR/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
