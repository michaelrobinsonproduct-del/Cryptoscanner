# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T12:15:16.006788+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49107750215
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9315a4eed04a000dee18fcb76e98634a3eed2200 (atomic ledger/results publication)
**Ledger generation:** 4003 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PIEVERSE/USD | 4.7132 | 88.559 | 73.648 | +10.43% | +1.84% | 1.57x | 8.9 | 2026-12-13T12:15:08.478650+00:00 | Not calibrated | STRONG 89/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 60.84 | 88.549 | 72.478 | +2.61% | +0.21% | 6.02x | 1.6 | 2026-12-13T12:15:08.478650+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | LTC/USD | 40.31 | 73.007 | 60.777 | +1.18% | +0.32% | 2.06x | 5.0 | 2026-12-13T12:15:08.478650+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XMR/USD | 346.08 | 66.460 | 50.577 | +0.45% | +0.18% | 6.91x | 10.7 | 2026-12-13T12:15:08.478650+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 5 | TAO/USD | 148.8322 | 64.076 | 48.875 | +0.72% | +0.04% | 2.65x | 3.2 | 2026-12-13T12:15:08.478650+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ETH/USD | 1470.83 | 63.207 | 61.363 | +0.91% | -0.24% | 1.30x | 0.1 | 2026-12-13T12:15:08.478650+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 7 | DOT/USD | 0.5521 | 62.928 | 48.290 | +2.60% | -0.07% | 3.41x | 3.6 | 2026-12-13T12:15:08.478650+00:00 | Not calibrated | MODERATE 61/100 | HIGH 66/100 | Watch | WATCH |
| 8 | DGAI/USD | 0.86737 | 61.379 | 60.885 | +5.00% | +0.55% | 0.77x | 38.2 | 2026-12-13T12:15:08.478650+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 9 | SOL/USD | 57.41 | 55.478 | 58.053 | +0.56% | +0.00% | 0.74x | 1.7 | 2026-12-13T12:15:08.478650+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TRX/USD | 0.274835 | 53.512 | 38.790 | +0.77% | -0.06% | 4.17x | 4.5 | 2026-12-13T12:15:08.478650+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |
| 11 | ZEC/USD | 717.04 | 52.645 | 57.293 | +0.43% | -0.25% | 0.66x | 1.4 | 2026-12-13T12:15:08.478650+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | NEAR/USD | 2.4948 | 52.083 | 57.705 | +0.87% | +0.07% | 0.40x | 6.8 | 2026-12-13T12:15:08.478650+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PIEVERSE/USD | 73.648 | 4.7132 | +1.84% | 1.57x |
| 2 | HYPE/USD | 72.478 | 60.84 | +0.21% | 6.02x |
| 3 | ETH/USD | 61.363 | 1470.83 | -0.24% | 1.30x |
| 4 | DGAI/USD | 60.885 | 0.86737 | +0.55% | 0.77x |
| 5 | LTC/USD | 60.777 | 40.31 | +0.32% | 2.06x |
| 6 | SOL/USD | 58.053 | 57.41 | +0.00% | 0.74x |
| 7 | NEAR/USD | 57.705 | 2.4948 | +0.07% | 0.40x |
| 8 | ZEC/USD | 57.293 | 717.04 | -0.25% | 0.66x |
| 9 | XMR/USD | 50.577 | 346.08 | +0.18% | 6.91x |
| 10 | TAO/USD | 48.875 | 148.8322 | +0.04% | 2.65x |
| 11 | DOT/USD | 48.290 | 0.5521 | -0.07% | 3.41x |
| 12 | TRX/USD | 38.790 | 0.274835 | -0.06% | 4.17x |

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

- Persisted scans: 4003; predictions: 38264; observations: 2422162.
- Matured sampled outcomes across 1/6/24/48h: 112171; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 944 (sampled only; not a success-rate estimate).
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

**Writer:** 49107750215 · **Generation:** 4003 · **Legacy run:** 49107750215
**Main quote time:** 2026-12-13T12:15:16.006788+00:00 · **Legacy report time:** 2026-12-13T12:15:51.708581+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD ⭐ | 4.7132 | 88.56 | +1.84% | 1.57x | STRONG 99/100 | HIGH 60/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 60.84 | 88.55 | +0.21% | 6.02x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | LTC/USD ⭐ | 40.31 | 73.01 | +0.32% | 2.06x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XMR/USD | 346.08 | 66.46 | +0.18% | 6.91x | STRONG 73/100 | HIGH 61/100 | Watch |
| 5 | TAO/USD | 148.8322 | 64.08 | +0.04% | 2.65x | STRONG 77/100 | HIGH 55/100 | Watch |
| 6 | ETH/USD | 1470.83 | 63.21 | -0.24% | 1.30x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 7 | DOT/USD | 0.5521 | 62.93 | -0.07% | 3.41x | MODERATE 61/100 | HIGH 66/100 | Watch |
| 8 | DGAI/USD | 0.86737 | 61.38 | +0.55% | 0.77x | MODERATE 46/100 | VERY_HIGH 74/100 | Watch |
| 9 | SOL/USD | 57.41 | 55.48 | +0.00% | 0.74x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 10 | TRX/USD | 0.274835 | 53.51 | -0.06% | 4.17x | MODERATE 57/100 | HIGH 66/100 | Watch |
| 11 | ZEC/USD | 717.04 | 52.65 | -0.25% | 0.66x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | NEAR/USD | 2.4948 | 52.08 | +0.07% | 0.40x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 60.84 | 85.44 | +0.21% | 6.02x | 7468 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PIEVERSE/USD ⭐ | 4.7208 | 76.26 | +1.84% | 1.57x | 2230 | STRONG 83/100 | VERY_HIGH 72/100 | Watch |
| 3 | LTC/USD ⭐ | 40.37 | 63.27 | +0.32% | 2.06x | 14725 | STRONG 97/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PIEVERSE/USD, HYPE/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
