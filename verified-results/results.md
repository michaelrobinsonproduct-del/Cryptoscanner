# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T12:46:32.205921+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52751800136
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a472179620bf526a63a9d5601ecac21a5238f1fe (atomic ledger/results publication)
**Ledger generation:** 5941 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09921 | 114.023 | 97.609 | +10.75% | +0.28% | 3.99x | 2.0 | 2026-12-30T12:46:24.690720+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.4678 | 105.879 | 96.961 | +8.26% | +1.09% | 1.34x | 6.1 | 2026-12-30T12:46:24.690720+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ZEC/USD | 952.74 | 98.758 | 97.846 | +10.16% | +0.73% | 0.73x | 4.3 | 2026-12-30T12:46:24.690720+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | DASH/USD | 32.691 | 93.379 | 86.815 | +11.94% | +1.26% | 1.03x | 10.1 | 2026-12-30T12:46:24.690720+00:00 | Not calibrated | STRONG 77/100 | HIGH 68/100 | Watch | WATCH |
| 5 | PENGU/USD | 0.003562 | 89.681 | 93.252 | +8.70% | +0.28% | 0.50x | 5.6 | 2026-12-30T12:46:24.690720+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.04294 | 83.705 | 85.706 | +5.22% | -0.02% | 0.81x | 11.7 | 2026-12-30T12:46:24.690720+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | WLD/USD | 0.2538 | 78.936 | 71.533 | +5.79% | +0.75% | 1.36x | 11.9 | 2026-12-30T12:46:24.690720+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 8 | UNI/USD | 4.6591 | 76.666 | 71.154 | +3.23% | -0.15% | 1.63x | 4.3 | 2026-12-30T12:46:24.690720+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ENA/USD | 0.1253 | 74.393 | 75.306 | +7.28% | +0.32% | 0.75x | 16.0 | 2026-12-30T12:46:24.690720+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XPL/USD | 0.02536 | 72.715 | 70.149 | +7.19% | +0.24% | 1.14x | 11.8 | 2026-12-30T12:46:24.690720+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 11 | ETH/USD | 1577.59 | 72.625 | 73.833 | +2.69% | +0.08% | 0.84x | 0.1 | 2026-12-30T12:46:24.690720+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 12 | SOL/USD | 60.32 | 63.784 | 66.211 | +1.72% | +0.05% | 0.73x | 1.7 | 2026-12-30T12:46:24.690720+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.846 | 952.74 | +0.73% | 0.73x |
| 2 | CC/USD | 97.609 | 0.09921 | +0.28% | 3.99x |
| 3 | NEAR/USD | 96.961 | 2.4678 | +1.09% | 1.34x |
| 4 | PENGU/USD | 93.252 | 0.003562 | +0.28% | 0.50x |
| 5 | DASH/USD | 86.815 | 32.691 | +1.26% | 1.03x |
| 6 | NIGHT/USD | 85.706 | 0.04294 | -0.02% | 0.81x |
| 7 | ENA/USD | 75.306 | 0.1253 | +0.32% | 0.75x |
| 8 | ETH/USD | 73.833 | 1577.59 | +0.08% | 0.84x |
| 9 | WLD/USD | 71.533 | 0.2538 | +0.75% | 1.36x |
| 10 | UNI/USD | 71.154 | 4.6591 | -0.15% | 1.63x |
| 11 | XPL/USD | 70.149 | 0.02536 | +0.24% | 1.14x |
| 12 | SOL/USD | 66.211 | 60.32 | +0.05% | 0.73x |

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

- Persisted scans: 5941; predictions: 57322; observations: 3587845.
- Matured sampled outcomes across 1/6/24/48h: 174789; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52751800136 · **Generation:** 5941 · **Legacy run:** 52751800136
**Main quote time:** 2026-12-30T12:46:32.205921+00:00 · **Legacy report time:** 2026-12-30T12:47:18.516562+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09921 | 114.02 | +0.28% | 3.99x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.4678 | 105.88 | +1.09% | 1.34x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | ZEC/USD | 952.74 | 98.76 | +0.73% | 0.73x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 4 | DASH/USD ⭐ | 32.691 | 93.38 | +1.26% | 1.03x | STRONG 87/100 | HIGH 68/100 | Watch |
| 5 | PENGU/USD | 0.003562 | 89.68 | +0.28% | 0.50x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 6 | NIGHT/USD | 0.04294 | 83.70 | -0.02% | 0.81x | WEAK 42/100 | VERY_HIGH 74/100 | Watch |
| 7 | WLD/USD ⭐ | 0.2538 | 78.94 | +0.75% | 1.36x | STRONG 89/100 | HIGH 61/100 | Watch |
| 8 | UNI/USD | 4.6591 | 76.67 | -0.15% | 1.63x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 9 | ENA/USD | 0.1253 | 74.39 | +0.32% | 0.75x | MODERATE 62/100 | VERY_HIGH 76/100 | Watch |
| 10 | XPL/USD | 0.02536 | 72.71 | +0.24% | 1.14x | MODERATE 66/100 | VERY_HIGH 80/100 | Watch |
| 11 | ETH/USD | 1577.59 | 72.62 | +0.08% | 0.84x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 12 | SOL/USD | 60.32 | 63.78 | +0.05% | 0.73x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09936 | 97.98 | +0.28% | 3.99x | 17107 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.4698 | 89.66 | +1.09% | 1.34x | 23135 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | DASH/USD ⭐ | 32.753 | 84.02 | +1.26% | 1.03x | 4750 | STRONG 87/100 | HIGH 62/100 | Watch |
| 4 | USELESS/USD | 0.11198 | 77.95 | +0.27% | 1.86x | 2895 | STRONG 74/100 | VERY_HIGH 72/100 | Watch |
| 5 | WLD/USD ⭐ | 0.2538 | 77.86 | +0.75% | 1.36x | 3593 | STRONG 94/100 | HIGH 55/100 | Watch |

**Same-run overlap:** CC/USD, NEAR/USD, DASH/USD, WLD/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
