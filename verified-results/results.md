# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T05:28:25.902925+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49470745144
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e1b74a0863c6e94747f711000cc669b8ef978f30 (atomic ledger/results publication)
**Ledger generation:** 4210 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00773 | 79.606 | 79.787 | +6.33% | -0.39% | 1.18x | 12.9 | 2026-12-15T05:28:18.457878+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | SAPIEN/USD | 0.04121 | 74.050 | 76.036 | +7.26% | -0.74% | 1.17x | 2.4 | 2026-12-15T05:28:18.457878+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | QNT/USD | 114.8 | 72.159 | 60.896 | +3.25% | -0.75% | 2.98x | 12.2 | 2026-12-15T05:28:18.457878+00:00 | Not calibrated | MODERATE 61/100 | HIGH 67/100 | Watch | WATCH |
| 4 | TRUST/USD | 0.08607 | 68.594 | 65.693 | +5.84% | +0.60% | 0.99x | 15.1 | 2026-12-15T05:28:18.457878+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.09284 | 52.873 | 52.102 | +2.02% | +0.20% | 0.98x | 10.8 | 2026-12-15T05:28:18.457878+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XMR/USD | 356.34 | 52.115 | 52.750 | +0.88% | -0.34% | 1.11x | 16.9 | 2026-12-15T05:28:18.457878+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 7 | TAO/USD | 144.9368 | 51.991 | 52.544 | +0.42% | -0.94% | 1.41x | 10.8 | 2026-12-15T05:28:18.457878+00:00 | Not calibrated | WEAK 41/100 | HIGH 67/100 | Watch | WATCH |
| 8 | ARB/USD | 0.0975 | 47.714 | 37.292 | +0.62% | -0.92% | 14.11x | 10.3 | 2026-12-15T05:28:18.457878+00:00 | Not calibrated | MODERATE 49/100 | HIGH 67/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.03474 | 43.154 | 50.959 | +0.96% | -0.46% | 0.45x | 5.8 | 2026-12-15T05:28:18.457878+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | TIA/USD | 0.2278 | 41.517 | 34.731 | +0.98% | -1.64% | 5.05x | 8.8 | 2026-12-15T05:28:18.457878+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 11 | ENA/USD | 0.1008 | 29.616 | 42.238 | +1.31% | -0.89% | 0.18x | 19.9 | 2026-12-15T05:28:18.457878+00:00 | Not calibrated | WEAK 15/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 12 | XAUT/USD | 3683.3 | 29.600 | 39.841 | +1.00% | -0.08% | 0.02x | 0.3 | 2026-12-15T05:28:18.457878+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 79.787 | 0.00773 | -0.39% | 1.18x |
| 2 | SAPIEN/USD | 76.036 | 0.04121 | -0.74% | 1.17x |
| 3 | TRUST/USD | 65.693 | 0.08607 | +0.60% | 0.99x |
| 4 | QNT/USD | 60.896 | 114.8 | -0.75% | 2.98x |
| 5 | XMR/USD | 52.750 | 356.34 | -0.34% | 1.11x |
| 6 | TAO/USD | 52.544 | 144.9368 | -0.94% | 1.41x |
| 7 | ALGO/USD | 52.102 | 0.09284 | +0.20% | 0.98x |
| 8 | NIGHT/USD | 50.959 | 0.03474 | -0.46% | 0.45x |
| 9 | ENA/USD | 42.238 | 0.1008 | -0.89% | 0.18x |
| 10 | XAUT/USD | 39.841 | 3683.3 | -0.08% | 0.02x |
| 11 | ARB/USD | 37.292 | 0.0975 | -0.92% | 14.11x |
| 12 | TIA/USD | 34.731 | 0.2278 | -1.64% | 5.05x |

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

- Persisted scans: 4210; predictions: 40460; observations: 2546766.
- Matured sampled outcomes across 1/6/24/48h: 120761; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 979 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49470745144 · **Generation:** 4210 · **Legacy run:** 49470745144
**Main quote time:** 2026-12-15T05:28:25.902925+00:00 · **Legacy report time:** 2026-12-15T05:28:53.976612+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00773 | 79.61 | -0.39% | 1.18x | MODERATE 45/100 | VERY_HIGH 74/100 | Watch |
| 2 | SAPIEN/USD | 0.04121 | 74.05 | -0.74% | 1.17x | MODERATE 47/100 | VERY_HIGH 73/100 | Watch |
| 3 | QNT/USD | 114.8 | 72.16 | -0.75% | 2.98x | MODERATE 61/100 | HIGH 67/100 | Watch |
| 4 | TRUST/USD | 0.08607 | 68.59 | +0.60% | 0.99x | MODERATE 59/100 | VERY_HIGH 73/100 | Watch |
| 5 | ALGO/USD | 0.09284 | 52.87 | +0.20% | 0.98x | WEAK 41/100 | HIGH 68/100 | Watch |
| 6 | XMR/USD | 356.34 | 52.12 | -0.34% | 1.11x | WEAK 31/100 | VERY_HIGH 74/100 | Do nothing |
| 7 | TAO/USD | 144.9368 | 51.99 | -0.94% | 1.41x | WEAK 41/100 | HIGH 67/100 | Watch |
| 8 | ARB/USD | 0.0975 | 47.71 | -0.92% | 14.11x | MODERATE 49/100 | HIGH 67/100 | Watch |
| 9 | NIGHT/USD | 0.03474 | 43.15 | -0.46% | 0.45x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | TIA/USD | 0.2278 | 41.52 | -1.64% | 5.05x | MODERATE 51/100 | VERY_HIGH 70/100 | Do nothing |
| 11 | ENA/USD | 0.1008 | 29.62 | -0.89% | 0.18x | WEAK 15/100 | VERY_HIGH 82/100 | Do nothing |
| 12 | XAUT/USD | 3683.3 | 29.60 | -0.08% | 0.02x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
