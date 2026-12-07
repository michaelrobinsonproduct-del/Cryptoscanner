# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T17:54:03.263137+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47883386909
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** bc561c517390540b4842eb84a4d15cab92c93410 (atomic ledger/results publication)
**Ledger generation:** 3420 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 618; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 600; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 314.06 | 107.393 | 86.258 | +5.31% | +1.23% | 2.65x | 11.8 | 2026-12-07T17:53:56.721213+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 24.459 | 82.845 | 75.226 | +4.23% | +1.13% | 1.19x | 9.4 | 2026-12-07T17:53:56.721213+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.612e-06 | 82.708 | 72.439 | +2.94% | +0.36% | 1.85x | 5.5 | 2026-12-07T17:53:56.721213+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XBT/USD | 47341.9 | 74.049 | 69.418 | +2.06% | +0.50% | 1.21x | 0.0 | 2026-12-07T17:53:56.721213+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 5 | PIEVERSE/USD | 3.7705 | 73.837 | 77.126 | +8.58% | -0.11% | 0.73x | 11.7 | 2026-12-07T17:53:56.721213+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | XRP/USD | 0.78905 | 70.447 | 72.747 | +2.58% | +1.00% | 0.27x | 0.6 | 2026-12-07T17:53:56.721213+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.4832 | 70.097 | 76.370 | +6.78% | +0.18% | 0.28x | 5.4 | 2026-12-07T17:53:56.721213+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | XPL/USD | 0.02562 | 69.100 | 74.210 | +9.39% | +0.82% | 0.08x | 11.7 | 2026-12-07T17:53:56.721213+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | ETH/USD | 1453.27 | 65.840 | 66.008 | +1.58% | +0.29% | 0.84x | 0.1 | 2026-12-07T17:53:56.721213+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XLM/USD | 0.122343 | 60.467 | 63.422 | +2.24% | +0.88% | 0.27x | 6.6 | 2026-12-07T17:53:56.721213+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | BCH/USD | 184.49 | 58.338 | 55.405 | +2.27% | +0.24% | 1.17x | 4.3 | 2026-12-07T17:53:56.721213+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 12 | LTC/USD | 34.86 | 54.727 | 55.762 | +0.52% | +0.46% | 0.67x | 5.7 | 2026-12-07T17:53:56.721213+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 86.258 | 314.06 | +1.23% | 2.65x |
| 2 | PIEVERSE/USD | 77.126 | 3.7705 | -0.11% | 0.73x |
| 3 | PEARL/USD | 76.370 | 1.4832 | +0.18% | 0.28x |
| 4 | VVV/USD | 75.226 | 24.459 | +1.13% | 1.19x |
| 5 | XPL/USD | 74.210 | 0.02562 | +0.82% | 0.08x |
| 6 | XRP/USD | 72.747 | 0.78905 | +1.00% | 0.27x |
| 7 | PEPE/USD | 72.439 | 3.612e-06 | +0.36% | 1.85x |
| 8 | XBT/USD | 69.418 | 47341.9 | +0.50% | 1.21x |
| 9 | ETH/USD | 66.008 | 1453.27 | +0.29% | 0.84x |
| 10 | XLM/USD | 63.422 | 0.122343 | +0.88% | 0.27x |
| 11 | LTC/USD | 55.762 | 34.86 | +0.46% | 0.67x |
| 12 | BCH/USD | 55.405 | 184.49 | +0.24% | 1.17x |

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

- Persisted scans: 3420; predictions: 31964; observations: 2074244.
- Matured sampled outcomes across 1/6/24/48h: 91183; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 627 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47883386909 · **Generation:** 3420 · **Legacy run:** 47883386909
**Main quote time:** 2026-12-07T17:54:03.263137+00:00 · **Legacy report time:** 2026-12-07T17:54:46.672960+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 314.06 | 107.39 | +1.23% | 2.65x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 24.459 | 82.85 | +1.13% | 1.19x | STRONG 86/100 | HIGH 62/100 | Watch |
| 3 | PEPE/USD ⭐ | 3.612e-06 | 82.71 | +0.36% | 1.85x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 4 | XBT/USD ⭐ | 47341.9 | 74.05 | +0.50% | 1.21x | STRONG 82/100 | HIGH 62/100 | Watch |
| 5 | PIEVERSE/USD | 3.7705 | 73.84 | -0.11% | 0.73x | WEAK 37/100 | VERY_HIGH 82/100 | Watch |
| 6 | XRP/USD | 0.78905 | 70.45 | +1.00% | 0.27x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 7 | PEARL/USD | 1.4832 | 70.10 | +0.18% | 0.28x | MODERATE 55/100 | VERY_HIGH 75/100 | Watch |
| 8 | XPL/USD | 0.02562 | 69.10 | +0.82% | 0.08x | MODERATE 60/100 | VERY_HIGH 81/100 | Watch |
| 9 | ETH/USD | 1453.27 | 65.84 | +0.29% | 0.84x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 10 | XLM/USD | 0.122343 | 60.47 | +0.88% | 0.27x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 11 | BCH/USD | 184.49 | 58.34 | +0.24% | 1.17x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 12 | LTC/USD | 34.86 | 54.73 | +0.46% | 0.67x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 314.06 | 95.26 | +1.23% | 2.65x | 13120 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 24.459 | 86.37 | +1.13% | 1.19x | 8985 | STRONG 88/100 | HIGH 62/100 | Watch |
| 3 | XBT/USD ⭐ | 47317.7 | 78.42 | +0.50% | 1.21x | 178648 | STRONG 84/100 | HIGH 62/100 | Watch |
| 4 | PEPE/USD ⭐ | 3.615e-06 | 77.52 | +0.36% | 1.85x | 9025 | STRONG 94/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XMR/USD, VVV/USD, PEPE/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
