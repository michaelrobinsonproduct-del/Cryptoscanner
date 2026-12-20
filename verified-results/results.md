# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T16:37:38.313427+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50650504112
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c89f4a8305fa3e86b76ec7ceb825a75943d6ca63 (atomic ledger/results publication)
**Ledger generation:** 4798 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.04111 | 95.212 | 78.870 | +5.38% | +0.27% | 3.46x | 2.4 | 2026-12-20T16:37:29.995397+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PIEVERSE/USD | 3.8438 | 85.049 | 70.714 | +6.91% | +0.08% | 2.39x | 15.9 | 2026-12-20T16:37:29.995397+00:00 | Not calibrated | STRONG 83/100 | HIGH 66/100 | Watch | WATCH |
| 3 | PROS/USD | 0.6646 | 80.397 | 66.166 | +10.69% | +0.33% | 2.26x | 22.6 | 2026-12-20T16:37:29.995397+00:00 | Not calibrated | STRONG 85/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.10955 | 74.793 | 71.144 | +4.85% | +1.06% | 0.83x | 11.0 | 2026-12-20T16:37:29.995397+00:00 | Not calibrated | MODERATE 62/100 | HIGH 68/100 | Watch | WATCH |
| 5 | VET/USD | 0.004723 | 62.080 | 48.558 | +3.53% | -0.30% | 2.60x | 17.0 | 2026-12-20T16:37:29.995397+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | PONS/USD | 0.1626 | 61.030 | 66.071 | +5.72% | +0.18% | 0.40x | 12.3 | 2026-12-20T16:37:29.995397+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | LTC/USD | 43.93 | 53.964 | 55.617 | +0.25% | +0.14% | 0.77x | 2.3 | 2026-12-20T16:37:29.995397+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 8 | PEARL/USD | 1.4996 | 52.860 | 51.038 | +2.54% | -0.11% | 1.24x | 4.0 | 2026-12-20T16:37:29.995397+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | GEN/USD | 0.02503 | 52.092 | 45.536 | +4.51% | -1.69% | 4.20x | 36.1 | 2026-12-20T16:37:29.995397+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | BCH/USD | 184.33 | 47.680 | 32.355 | +0.34% | +0.07% | 9.14x | 6.5 | 2026-12-20T16:37:29.995397+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |
| 11 | LUNA/USD | 3.806e-05 | 41.384 | 31.057 | +1.14% | -0.93% | 4.40x | 15.7 | 2026-12-20T16:37:29.995397+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 79/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 78.870 | 0.04111 | +0.27% | 3.46x |
| 2 | ALGO/USD | 71.144 | 0.10955 | +1.06% | 0.83x |
| 3 | PIEVERSE/USD | 70.714 | 3.8438 | +0.08% | 2.39x |
| 4 | PROS/USD | 66.166 | 0.6646 | +0.33% | 2.26x |
| 5 | PONS/USD | 66.071 | 0.1626 | +0.18% | 0.40x |
| 6 | LTC/USD | 55.617 | 43.93 | +0.14% | 0.77x |
| 7 | PEARL/USD | 51.038 | 1.4996 | -0.11% | 1.24x |
| 8 | VET/USD | 48.558 | 0.004723 | -0.30% | 2.60x |
| 9 | GEN/USD | 45.536 | 0.02503 | -1.69% | 4.20x |
| 10 | BCH/USD | 32.355 | 184.33 | +0.07% | 9.14x |
| 11 | LUNA/USD | 31.057 | 3.806e-05 | -0.93% | 4.40x |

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

- Persisted scans: 4798; predictions: 47190; observations: 2899140.
- Matured sampled outcomes across 1/6/24/48h: 139382; gap abstentions: 45870. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50650504112 · **Generation:** 4798 · **Legacy run:** 50650504112
**Main quote time:** 2026-12-20T16:37:38.313427+00:00 · **Legacy report time:** 2026-12-20T16:38:22.290234+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04111 | 95.21 | +0.27% | 3.46x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PIEVERSE/USD ⭐ | 3.8438 | 85.05 | +0.08% | 2.39x | STRONG 93/100 | HIGH 66/100 | Watch |
| 3 | PROS/USD ⭐ | 0.6646 | 80.40 | +0.33% | 2.26x | STRONG 95/100 | VERY_HIGH 72/100 | Watch |
| 4 | ALGO/USD | 0.10955 | 74.79 | +1.06% | 0.83x | MODERATE 62/100 | HIGH 68/100 | Watch |
| 5 | VET/USD | 0.004723 | 62.08 | -0.30% | 2.60x | MODERATE 56/100 | VERY_HIGH 72/100 | Watch |
| 6 | PONS/USD | 0.1626 | 61.03 | +0.18% | 0.40x | MODERATE 46/100 | VERY_HIGH 81/100 | Watch |
| 7 | LTC/USD | 43.93 | 53.96 | +0.14% | 0.77x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 8 | PEARL/USD | 1.4996 | 52.86 | -0.11% | 1.24x | WEAK 36/100 | VERY_HIGH 73/100 | Watch |
| 9 | GEN/USD | 0.02503 | 52.09 | -1.69% | 4.20x | WEAK 41/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | BCH/USD | 184.33 | 47.68 | +0.07% | 9.14x | MODERATE 69/100 | HIGH 60/100 | Watch |
| 11 | LUNA/USD | 3.806e-05 | 41.38 | -0.93% | 4.40x | MODERATE 46/100 | VERY_HIGH 79/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04099 | 96.35 | +0.27% | 3.46x | 16848 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PIEVERSE/USD ⭐ | 3.8447 | 78.01 | +0.08% | 2.39x | 3186 | STRONG 89/100 | HIGH 66/100 | Watch |
| 3 | PROS/USD ⭐ | 0.6636 | 77.50 | +0.33% | 2.26x | 5582 | STRONG 94/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** NIGHT/USD, PIEVERSE/USD, PROS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
