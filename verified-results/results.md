# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T00:14:19.396135+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52643159902
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 999d58e07666d3d22373ebc9885ba91052bd7ced (atomic ledger/results publication)
**Ledger generation:** 5870 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.3025 | 82.581 | 59.887 | +1.01% | +1.54% | 30.86x | 4.4 | 2026-12-30T00:14:10.523243+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 867.16 | 75.187 | 55.436 | +0.27% | +0.95% | 3.36x | 2.9 | 2026-12-30T00:14:10.523243+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XLM/USD | 0.1103 | 62.363 | 55.742 | +0.35% | +0.22% | 1.55x | 3.4 | 2026-12-30T00:14:10.523243+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 4 | CC/USD | 0.09035 | 59.855 | 54.673 | +0.86% | +0.02% | 1.51x | 1.1 | 2026-12-30T00:14:10.523243+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 5 | STRK/USD | 0.05927 | 52.684 | 47.623 | +1.01% | +1.57% | 0.72x | 10.1 | 2026-12-30T00:14:10.523243+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | FET/USD | 0.0727 | 40.616 | 21.461 | +0.55% | +0.83% | 2.54x | 27.6 | 2026-12-30T00:14:10.523243+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | RIVER/USD | 1.6575 | 32.235 | 30.464 | +0.83% | +0.38% | 0.99x | 17.6 | 2026-12-30T00:14:10.523243+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | PONS/USD | 0.1227 | 28.797 | 23.372 | +0.66% | +1.90% | 0.59x | 24.5 | 2026-12-30T00:14:10.523243+00:00 | Not calibrated | WEAK 34/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 59.887 | 2.3025 | +1.54% | 30.86x |
| 2 | XLM/USD | 55.742 | 0.1103 | +0.22% | 1.55x |
| 3 | ZEC/USD | 55.436 | 867.16 | +0.95% | 3.36x |
| 4 | CC/USD | 54.673 | 0.09035 | +0.02% | 1.51x |
| 5 | STRK/USD | 47.623 | 0.05927 | +1.57% | 0.72x |
| 6 | RIVER/USD | 30.464 | 1.6575 | +0.38% | 0.99x |
| 7 | PONS/USD | 23.372 | 0.1227 | +1.90% | 0.59x |
| 8 | FET/USD | 21.461 | 0.0727 | +0.83% | 2.54x |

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

- Persisted scans: 5870; predictions: 56474; observations: 3544941.
- Matured sampled outcomes across 1/6/24/48h: 172103; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1154 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 16; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52643159902 · **Generation:** 5870 · **Legacy run:** 52643159902
**Main quote time:** 2026-12-30T00:14:19.396135+00:00 · **Legacy report time:** 2026-12-30T00:15:06.603812+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.3025 | 82.58 | +1.54% | 30.86x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 867.16 | 75.19 | +0.95% | 3.36x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XLM/USD ⭐ | 0.1103 | 62.36 | +0.22% | 1.55x | STRONG 86/100 | HIGH 55/100 | Consider small entry |
| 4 | CC/USD ⭐ | 0.09035 | 59.86 | +0.02% | 1.51x | STRONG 75/100 | HIGH 55/100 | Watch |
| 5 | STRK/USD ⭐ | 0.05927 | 52.68 | +1.57% | 0.72x | MODERATE 61/100 | VERY_HIGH 76/100 | Watch |
| 6 | FET/USD | 0.0727 | 40.62 | +0.83% | 2.54x | MODERATE 65/100 | VERY_HIGH 79/100 | Watch |
| 7 | RIVER/USD ⭐ | 1.6575 | 32.24 | +0.38% | 0.99x | MODERATE 51/100 | VERY_HIGH 73/100 | Watch |
| 8 | PONS/USD | 0.1227 | 28.80 | +1.90% | 0.59x | WEAK 34/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.110329 | 60.25 | +0.38% | 3.57x | 8369 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 867.49 | 60.11 | +0.27% | 3.04x | 48364 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | CC/USD ⭐ | 0.09031 | 59.79 | +0.78% | 3.28x | 15376 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 4 | NEAR/USD ⭐ | 2.3001 | 58.92 | +0.95% | 35.03x | 14391 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 5 | STRK/USD ⭐ | 0.05923 | 45.70 | +1.01% | 1.01x | 10142 | MODERATE 63/100 | HIGH 68/100 | Watch |
| 6 | XMR/USD | 396.69 | 40.41 | +0.22% | 1.90x | 6595 | MODERATE 65/100 | HIGH 55/100 | Watch |
| 7 | RIVER/USD ⭐ | 1.6575 | 38.28 | +0.73% | 1.51x | 3749 | MODERATE 69/100 | HIGH 66/100 | Watch |
| 8 | AKT/USD | 0.3511 | 30.34 | +0.63% | 4.73x | 1796 | MODERATE 65/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** NEAR/USD, ZEC/USD, XLM/USD, CC/USD, STRK/USD, RIVER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
