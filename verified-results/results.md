# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T10:00:18.707035+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49095235990
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** eeeab7cfa28c51bb93e26c076dd2f8d13a3c7b4e (atomic ledger/results publication)
**Ledger generation:** 3993 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | KAS/USD | 0.02485 | 91.505 | 77.108 | +11.54% | -0.12% | 3.35x | 12.1 | 2026-12-13T10:00:12.238820+00:00 | Not calibrated | STRONG 71/100 | HIGH 67/100 | Watch | WATCH |
| 2 | ICNT/USD | 0.307 | 71.547 | 74.861 | +8.40% | -0.55% | 0.94x | 9.8 | 2026-12-13T10:00:12.238820+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | UNI/USD | 4.0029 | 68.236 | 76.930 | +5.71% | +0.16% | 0.05x | 6.0 | 2026-12-13T10:00:12.238820+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | VVV/USD | 23.534 | 65.326 | 74.100 | +5.69% | -0.02% | 0.13x | 7.6 | 2026-12-13T10:00:12.238820+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | HYPE/USD | 60.96 | 65.161 | 73.896 | +2.82% | +0.10% | 0.08x | 1.6 | 2026-12-13T10:00:12.238820+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ETH/USD | 1485.85 | 64.581 | 68.577 | +1.94% | -0.08% | 0.64x | 0.1 | 2026-12-13T10:00:12.238820+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ZEC/USD | 729.01 | 64.549 | 67.667 | +2.10% | +0.31% | 0.53x | 4.1 | 2026-12-13T10:00:12.238820+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | PIEVERSE/USD | 4.5428 | 62.647 | 66.915 | +6.43% | +0.12% | 0.51x | 22.0 | 2026-12-13T10:00:12.238820+00:00 | Not calibrated | WEAK 41/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | LTC/USD | 40.63 | 61.071 | 66.418 | +1.98% | -0.05% | 0.49x | 4.9 | 2026-12-13T10:00:12.238820+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XRP/USD | 0.78678 | 59.357 | 62.947 | +1.24% | -0.05% | 0.66x | 1.4 | 2026-12-13T10:00:12.238820+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5569 | 59.117 | 55.478 | +3.49% | -0.11% | 1.42x | 1.8 | 2026-12-13T10:00:12.238820+00:00 | Not calibrated | MODERATE 50/100 | HIGH 66/100 | Watch | WATCH |
| 12 | NEAR/USD | 2.5153 | 58.949 | 64.132 | +1.70% | +0.16% | 0.40x | 5.6 | 2026-12-13T10:00:12.238820+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | KAS/USD | 77.108 | 0.02485 | -0.12% | 3.35x |
| 2 | UNI/USD | 76.930 | 4.0029 | +0.16% | 0.05x |
| 3 | ICNT/USD | 74.861 | 0.307 | -0.55% | 0.94x |
| 4 | VVV/USD | 74.100 | 23.534 | -0.02% | 0.13x |
| 5 | HYPE/USD | 73.896 | 60.96 | +0.10% | 0.08x |
| 6 | ETH/USD | 68.577 | 1485.85 | -0.08% | 0.64x |
| 7 | ZEC/USD | 67.667 | 729.01 | +0.31% | 0.53x |
| 8 | PIEVERSE/USD | 66.915 | 4.5428 | +0.12% | 0.51x |
| 9 | LTC/USD | 66.418 | 40.63 | -0.05% | 0.49x |
| 10 | NEAR/USD | 64.132 | 2.5153 | +0.16% | 0.40x |
| 11 | XRP/USD | 62.947 | 0.78678 | -0.05% | 0.66x |
| 12 | DOT/USD | 55.478 | 0.5569 | -0.11% | 1.42x |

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

- Persisted scans: 3993; predictions: 38144; observations: 2416142.
- Matured sampled outcomes across 1/6/24/48h: 111727; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 931 (sampled only; not a success-rate estimate).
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

**Writer:** 49095235990 · **Generation:** 3993 · **Legacy run:** 49095235990
**Main quote time:** 2026-12-13T10:00:18.707035+00:00 · **Legacy report time:** 2026-12-13T10:00:54.840219+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | KAS/USD | 0.02485 | 91.50 | -0.12% | 3.35x | STRONG 71/100 | HIGH 67/100 | Watch |
| 2 | ICNT/USD | 0.307 | 71.55 | -0.55% | 0.94x | WEAK 41/100 | VERY_HIGH 73/100 | Watch |
| 3 | UNI/USD | 4.0029 | 68.24 | +0.16% | 0.05x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 4 | VVV/USD | 23.534 | 65.33 | -0.02% | 0.13x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 5 | HYPE/USD | 60.96 | 65.16 | +0.10% | 0.08x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 6 | ETH/USD | 1485.85 | 64.58 | -0.08% | 0.64x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 7 | ZEC/USD | 729.01 | 64.55 | +0.31% | 0.53x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 8 | PIEVERSE/USD | 4.5428 | 62.65 | +0.12% | 0.51x | WEAK 41/100 | EXTREME 87/100 | Do nothing |
| 9 | LTC/USD | 40.63 | 61.07 | -0.05% | 0.49x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 10 | XRP/USD | 0.78678 | 59.36 | -0.05% | 0.66x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 11 | DOT/USD | 0.5569 | 59.12 | -0.11% | 1.42x | MODERATE 50/100 | HIGH 66/100 | Watch |
| 12 | NEAR/USD | 2.5153 | 58.95 | +0.16% | 0.40x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |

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
