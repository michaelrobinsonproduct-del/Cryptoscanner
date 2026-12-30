# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T11:23:57.031384+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52739126835
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a9da13dccd788f98a4b4e52cf68734bd3b11d46f (atomic ledger/results publication)
**Ledger generation:** 5934 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.4524 | 113.026 | 97.552 | +7.58% | +0.09% | 3.94x | 4.9 | 2026-12-30T11:23:49.326506+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.12191 | 108.728 | 95.896 | +7.28% | -0.43% | 8.10x | 8.2 | 2026-12-30T11:23:49.326506+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | DASH/USD | 31.74 | 97.474 | 81.575 | +8.69% | +0.18% | 6.30x | 16.1 | 2026-12-30T11:23:49.326506+00:00 | Not calibrated | STRONG 89/100 | HIGH 61/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.0444 | 94.077 | 98.875 | +8.80% | +0.34% | 0.35x | 2.2 | 2026-12-30T11:23:49.326506+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ZEC/USD | 946.02 | 92.852 | 97.251 | +9.39% | +0.55% | 0.29x | 5.5 | 2026-12-30T11:23:49.326506+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | PENGU/USD | 0.003562 | 89.877 | 94.381 | +8.70% | -0.28% | 0.69x | 5.6 | 2026-12-30T11:23:49.326506+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1255 | 89.563 | 78.908 | +7.45% | -0.87% | 4.59x | 8.0 | 2026-12-30T11:23:49.326506+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 8 | CC/USD | 0.0973 | 85.234 | 96.726 | +8.62% | -1.27% | 0.49x | 3.1 | 2026-12-30T11:23:49.326506+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 9 | DOT/USD | 0.5449 | 84.324 | 70.245 | +5.13% | -0.18% | 2.73x | 1.8 | 2026-12-30T11:23:49.326506+00:00 | Not calibrated | STRONG 72/100 | HIGH 66/100 | Watch | WATCH |
| 10 | ETH/USD | 1585.73 | 82.213 | 76.659 | +3.22% | +0.06% | 1.52x | 1.8 | 2026-12-30T11:23:49.326506+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 11 | SUI/USD | 0.562 | 76.753 | 61.843 | +2.48% | -0.02% | 5.62x | 3.6 | 2026-12-30T11:23:49.326506+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XPL/USD | 0.02527 | 72.152 | 70.011 | +6.80% | -0.08% | 1.25x | 11.9 | 2026-12-30T11:23:49.326506+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 79/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 98.875 | 0.0444 | +0.34% | 0.35x |
| 2 | NEAR/USD | 97.552 | 2.4524 | +0.09% | 3.94x |
| 3 | ZEC/USD | 97.251 | 946.02 | +0.55% | 0.29x |
| 4 | CC/USD | 96.726 | 0.0973 | -1.27% | 0.49x |
| 5 | ALGO/USD | 95.896 | 0.12191 | -0.43% | 8.10x |
| 6 | PENGU/USD | 94.381 | 0.003562 | -0.28% | 0.69x |
| 7 | DASH/USD | 81.575 | 31.74 | +0.18% | 6.30x |
| 8 | ENA/USD | 78.908 | 0.1255 | -0.87% | 4.59x |
| 9 | ETH/USD | 76.659 | 1585.73 | +0.06% | 1.52x |
| 10 | DOT/USD | 70.245 | 0.5449 | -0.18% | 2.73x |
| 11 | XPL/USD | 70.011 | 0.02527 | -0.08% | 1.25x |
| 12 | SUI/USD | 61.843 | 0.562 | -0.02% | 5.62x |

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

- Persisted scans: 5934; predictions: 57238; observations: 3583616.
- Matured sampled outcomes across 1/6/24/48h: 174494; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 52739126835 · **Generation:** 5934 · **Legacy run:** 52739126835
**Main quote time:** 2026-12-30T11:23:57.031384+00:00 · **Legacy report time:** 2026-12-30T11:24:30.068294+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.4524 | 113.03 | +0.09% | 3.94x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ALGO/USD | 0.12191 | 108.73 | -0.43% | 8.10x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | DASH/USD ⭐ | 31.74 | 97.47 | +0.18% | 6.30x | STRONG 99/100 | HIGH 61/100 | Watch |
| 4 | NIGHT/USD | 0.0444 | 94.08 | +0.34% | 0.35x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 5 | ZEC/USD | 946.02 | 92.85 | +0.55% | 0.29x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 6 | PENGU/USD | 0.003562 | 89.88 | -0.28% | 0.69x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 7 | ENA/USD | 0.1255 | 89.56 | -0.87% | 4.59x | STRONG 75/100 | HIGH 61/100 | Watch |
| 8 | CC/USD | 0.0973 | 85.23 | -1.27% | 0.49x | MODERATE 48/100 | VERY_HIGH 80/100 | Do nothing |
| 9 | DOT/USD | 0.5449 | 84.32 | -0.18% | 2.73x | STRONG 72/100 | HIGH 66/100 | Watch |
| 10 | ETH/USD ⭐ | 1585.73 | 82.21 | +0.06% | 1.52x | STRONG 86/100 | HIGH 55/100 | Watch |
| 11 | SUI/USD | 0.562 | 76.75 | -0.02% | 5.62x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 12 | XPL/USD | 0.02527 | 72.15 | -0.08% | 1.25x | WEAK 41/100 | VERY_HIGH 79/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.4521 | 93.28 | +0.09% | 3.94x | 21394 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | DASH/USD ⭐ | 31.745 | 91.61 | +0.18% | 6.30x | 4131 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | STRK/USD | 0.0666 | 91.17 | +1.72% | 1.37x | 14646 | STRONG 86/100 | HIGH 61/100 | Watch |
| 4 | ETH/USD ⭐ | 1586.82 | 90.68 | +0.06% | 1.52x | 39068 | STRONG 90/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NEAR/USD, DASH/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
