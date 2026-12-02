# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T18:08:40.438469+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46935522080
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 50a2cd141775cc266d5a5f663f6f0d54bf1ed4e2 (atomic ledger/results publication)
**Ledger generation:** 2761 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SPACE/USD | 0.006648 | 76.615 | 71.460 | +8.66% | +1.47% | 0.78x | 10.5 | 2026-12-02T18:08:33.176937+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | USELESS/USD | 0.0995 | 70.558 | 77.412 | +7.60% | -0.47% | 0.55x | 9.0 | 2026-12-02T18:08:33.176937+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | PONS/USD | 0.1204 | 69.358 | 55.188 | +4.06% | -0.17% | 4.17x | 8.3 | 2026-12-02T18:08:33.176937+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | SENT/USD | 0.026776 | 66.134 | 60.657 | +4.41% | +0.44% | 1.33x | 3.4 | 2026-12-02T18:08:33.176937+00:00 | Not calibrated | STRONG 78/100 | HIGH 67/100 | Watch | WATCH |
| 5 | TAO/USD | 184.1534 | 60.654 | 54.613 | +1.39% | +0.40% | 1.41x | 9.6 | 2026-12-02T18:08:33.176937+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ZEUS/USD | 0.00541 | 51.509 | 63.704 | +7.34% | -1.48% | 0.52x | 37.0 | 2026-12-02T18:08:33.176937+00:00 | Not calibrated | WEAK 16/100 | EXTREME 92/100 | Do nothing | WATCH |
| 7 | CC/USD | 0.07718 | 50.944 | 51.312 | +2.89% | -0.28% | 1.10x | 9.1 | 2026-12-02T18:08:33.176937+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | XAUT/USD | 3643.5 | 45.606 | 43.412 | +1.51% | +0.10% | 1.17x | 0.3 | 2026-12-02T18:08:33.176937+00:00 | Not calibrated | MODERATE 48/100 | HIGH 67/100 | Watch | WATCH |
| 9 | QNT/USD | 146.27 | 45.310 | 50.119 | +2.00% | -0.31% | 0.67x | 6.2 | 2026-12-02T18:08:33.176937+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.291096 | 43.148 | 46.996 | +0.98% | +0.03% | 0.60x | 0.1 | 2026-12-02T18:08:33.176937+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | LINK/USD | 8.95823 | 39.703 | 49.832 | +0.59% | -0.10% | 0.04x | 3.8 | 2026-12-02T18:08:33.176937+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | UNI/USD | 4.856 | 31.991 | 42.211 | +0.92% | -0.16% | 0.06x | 3.3 | 2026-12-02T18:08:33.176937+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | USELESS/USD | 77.412 | 0.0995 | -0.47% | 0.55x |
| 2 | SPACE/USD | 71.460 | 0.006648 | +1.47% | 0.78x |
| 3 | ZEUS/USD | 63.704 | 0.00541 | -1.48% | 0.52x |
| 4 | SENT/USD | 60.657 | 0.026776 | +0.44% | 1.33x |
| 5 | PONS/USD | 55.188 | 0.1204 | -0.17% | 4.17x |
| 6 | TAO/USD | 54.613 | 184.1534 | +0.40% | 1.41x |
| 7 | CC/USD | 51.312 | 0.07718 | -0.28% | 1.10x |
| 8 | QNT/USD | 50.119 | 146.27 | -0.31% | 0.67x |
| 9 | LINK/USD | 49.832 | 8.95823 | -0.10% | 0.04x |
| 10 | TRX/USD | 46.996 | 0.291096 | +0.03% | 0.60x |
| 11 | XAUT/USD | 43.412 | 3643.5 | +0.10% | 1.17x |
| 12 | UNI/USD | 42.211 | 4.856 | -0.16% | 0.06x |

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

- Persisted scans: 2761; predictions: 25198; observations: 1674299.
- Matured sampled outcomes across 1/6/24/48h: 69374; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 329 (sampled only; not a success-rate estimate).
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

**Writer:** 46935522080 · **Generation:** 2761 · **Legacy run:** 46935522080
**Main quote time:** 2026-12-02T18:08:40.438469+00:00 · **Legacy report time:** 2026-12-02T18:09:54.069971+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SPACE/USD | 0.006648 | 76.61 | +1.47% | 0.78x | MODERATE 63/100 | VERY_HIGH 73/100 | Watch |
| 2 | USELESS/USD | 0.0995 | 70.56 | -0.47% | 0.55x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 3 | PONS/USD | 0.1204 | 69.36 | -0.17% | 4.17x | MODERATE 65/100 | VERY_HIGH 73/100 | Watch |
| 4 | SENT/USD ⭐ | 0.026776 | 66.13 | +0.44% | 1.33x | STRONG 88/100 | HIGH 67/100 | Watch |
| 5 | TAO/USD ⭐ | 184.1534 | 60.65 | +0.40% | 1.41x | STRONG 85/100 | HIGH 55/100 | Watch |
| 6 | ZEUS/USD | 0.00541 | 51.51 | -1.48% | 0.52x | WEAK 16/100 | EXTREME 92/100 | Do nothing |
| 7 | CC/USD | 0.07718 | 50.94 | -0.28% | 1.10x | WEAK 35/100 | VERY_HIGH 73/100 | Watch |
| 8 | XAUT/USD | 3643.5 | 45.61 | +0.10% | 1.17x | MODERATE 48/100 | HIGH 67/100 | Watch |
| 9 | QNT/USD | 146.27 | 45.31 | -0.31% | 0.67x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | TRX/USD | 0.291096 | 43.15 | +0.03% | 0.60x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |
| 11 | LINK/USD | 8.95823 | 39.70 | -0.10% | 0.04x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | UNI/USD | 4.856 | 31.99 | -0.16% | 0.06x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.026776 | 82.53 | +0.44% | 1.33x | 6442 | STRONG 96/100 | HIGH 67/100 | Watch |
| 2 | BILL/USD | 0.004801 | 77.63 | +1.66% | 1.41x | 2766 | STRONG 84/100 | HIGH 67/100 | Watch |
| 3 | TAO/USD ⭐ | 184.1534 | 55.90 | +0.40% | 1.41x | 5223 | STRONG 83/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SENT/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
