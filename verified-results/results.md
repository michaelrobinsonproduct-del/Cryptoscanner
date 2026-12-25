# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T18:56:50.642622+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51831837239
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** eab8bd2dea96ffe90be1e700aa30d54300b3a1a7 (atomic ledger/results publication)
**Ledger generation:** 5402 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.08665 | 86.749 | 73.071 | +5.03% | -0.26% | 2.73x | 2.3 | 2026-12-25T18:56:41.424444+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 2 | DGAI/USD | 0.70881 | 79.156 | 78.940 | +7.68% | +0.27% | 0.89x | 19.9 | 2026-12-25T18:56:41.424444+00:00 | Not calibrated | MODERATE 65/100 | HIGH 68/100 | Watch | WATCH |
| 3 | XMR/USD | 396.6 | 74.613 | 73.508 | +3.24% | -0.31% | 1.27x | 8.3 | 2026-12-25T18:56:41.424444+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.03776 | 69.806 | 64.730 | +3.99% | -0.42% | 1.72x | 2.6 | 2026-12-25T18:56:41.424444+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 5 | CAP/USD | 0.103866 | 62.956 | 72.338 | +8.36% | -0.31% | 0.22x | 20.8 | 2026-12-25T18:56:41.424444+00:00 | Not calibrated | WEAK 26/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | XBT/USD | 49450.1 | 55.787 | 58.791 | +0.54% | +0.08% | 0.66x | 0.0 | 2026-12-25T18:56:41.424444+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ETH/USD | 1574.75 | 52.771 | 61.401 | +0.92% | +0.03% | 0.12x | 0.1 | 2026-12-25T18:56:41.424444+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XRP/USD | 0.81404 | 51.492 | 58.048 | +0.44% | +0.09% | 0.30x | 0.1 | 2026-12-25T18:56:41.424444+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | BNB/USD | 465.85 | 39.389 | 38.822 | +0.53% | +0.13% | 0.99x | 0.2 | 2026-12-25T18:56:41.424444+00:00 | Not calibrated | WEAK 40/100 | HIGH 67/100 | Watch | WATCH |
| 10 | PEARL/USD | 1.458 | 38.422 | 39.574 | +0.86% | +0.08% | 0.84x | 5.5 | 2026-12-25T18:56:41.424444+00:00 | Not calibrated | WEAK 39/100 | HIGH 67/100 | Watch | WATCH |
| 11 | ANTS/USD | 0.504 | 37.107 | 41.707 | +1.47% | +0.00% | 0.54x | 7.9 | 2026-12-25T18:56:41.424444+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 78.940 | 0.70881 | +0.27% | 0.89x |
| 2 | XMR/USD | 73.508 | 396.6 | -0.31% | 1.27x |
| 3 | CC/USD | 73.071 | 0.08665 | -0.26% | 2.73x |
| 4 | CAP/USD | 72.338 | 0.103866 | -0.31% | 0.22x |
| 5 | NIGHT/USD | 64.730 | 0.03776 | -0.42% | 1.72x |
| 6 | ETH/USD | 61.401 | 1574.75 | +0.03% | 0.12x |
| 7 | XBT/USD | 58.791 | 49450.1 | +0.08% | 0.66x |
| 8 | XRP/USD | 58.048 | 0.81404 | +0.09% | 0.30x |
| 9 | ANTS/USD | 41.707 | 0.504 | +0.00% | 0.54x |
| 10 | PEARL/USD | 39.574 | 1.458 | +0.08% | 0.84x |
| 11 | BNB/USD | 38.822 | 465.85 | +0.13% | 0.99x |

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

- Persisted scans: 5402; predictions: 52500; observations: 3262216.
- Matured sampled outcomes across 1/6/24/48h: 156604; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51831837239 · **Generation:** 5402 · **Legacy run:** 51831837239
**Main quote time:** 2026-12-25T18:56:50.642622+00:00 · **Legacy report time:** 2026-12-25T18:57:22.073078+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.08665 | 86.75 | -0.26% | 2.73x | STRONG 73/100 | HIGH 61/100 | Watch |
| 2 | DGAI/USD | 0.70881 | 79.16 | +0.27% | 0.89x | MODERATE 65/100 | HIGH 68/100 | Watch |
| 3 | XMR/USD | 396.6 | 74.61 | -0.31% | 1.27x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 4 | NIGHT/USD | 0.03776 | 69.81 | -0.42% | 1.72x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 5 | CAP/USD | 0.103866 | 62.96 | -0.31% | 0.22x | WEAK 26/100 | EXTREME 88/100 | Do nothing |
| 6 | XBT/USD | 49450.1 | 55.79 | +0.08% | 0.66x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 7 | ETH/USD | 1574.75 | 52.77 | +0.03% | 0.12x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 8 | XRP/USD | 0.81404 | 51.49 | +0.09% | 0.30x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 9 | BNB/USD | 465.85 | 39.39 | +0.13% | 0.99x | WEAK 40/100 | HIGH 67/100 | Watch |
| 10 | PEARL/USD | 1.458 | 38.42 | +0.08% | 0.84x | WEAK 39/100 | HIGH 67/100 | Watch |
| 11 | ANTS/USD | 0.504 | 37.11 | +0.00% | 0.54x | WEAK 39/100 | VERY_HIGH 75/100 | Watch |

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
