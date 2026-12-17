# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T10:31:04.764428+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50030979586
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d3877fbf42a181e508c2ad7109a4ba19e9d71323 (atomic ledger/results publication)
**Ledger generation:** 4483 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 160.1843 | 108.524 | 93.622 | +5.93% | -0.02% | 3.36x | 5.8 | 2026-12-17T10:30:58.749751+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SUI/USD | 0.5572 | 107.020 | 92.561 | +5.75% | -0.11% | 4.98x | 5.4 | 2026-12-17T10:30:58.749751+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XLM/USD | 0.118057 | 95.016 | 79.925 | +4.09% | +0.14% | 2.44x | 7.4 | 2026-12-17T10:30:58.749751+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SOL/USD | 56.74 | 94.075 | 86.718 | +4.78% | +0.11% | 1.68x | 3.5 | 2026-12-17T10:30:58.749751+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1106 | 93.368 | 87.937 | +8.11% | +0.55% | 1.27x | 18.1 | 2026-12-17T10:30:58.749751+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 6 | AAVE/USD | 92.41 | 90.674 | 89.065 | +7.08% | -0.22% | 1.27x | 10.8 | 2026-12-17T10:30:58.749751+00:00 | Not calibrated | MODERATE 50/100 | HIGH 67/100 | Watch | WATCH |
| 7 | LINK/USD | 7.44188 | 89.610 | 95.540 | +6.99% | -0.26% | 0.54x | 8.9 | 2026-12-17T10:30:58.749751+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | ETH/USD | 1416.7 | 85.728 | 82.881 | +4.26% | +0.07% | 1.25x | 3.9 | 2026-12-17T10:30:58.749751+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ADA/USD | 0.126675 | 82.273 | 87.853 | +5.17% | -0.00% | 0.44x | 5.8 | 2026-12-17T10:30:58.749751+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | VVV/USD | 26.542 | 81.715 | 83.636 | +7.35% | +0.70% | 0.46x | 21.9 | 2026-12-17T10:30:58.749751+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | XBT/USD | 45398.6 | 79.535 | 76.308 | +3.22% | +0.27% | 1.19x | 2.5 | 2026-12-17T10:30:58.749751+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XRP/USD | 0.76 | 79.352 | 79.603 | +3.72% | +0.35% | 0.80x | 2.9 | 2026-12-17T10:30:58.749751+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LINK/USD | 95.540 | 7.44188 | -0.26% | 0.54x |
| 2 | TAO/USD | 93.622 | 160.1843 | -0.02% | 3.36x |
| 3 | SUI/USD | 92.561 | 0.5572 | -0.11% | 4.98x |
| 4 | AAVE/USD | 89.065 | 92.41 | -0.22% | 1.27x |
| 5 | ENA/USD | 87.937 | 0.1106 | +0.55% | 1.27x |
| 6 | ADA/USD | 87.853 | 0.126675 | -0.00% | 0.44x |
| 7 | SOL/USD | 86.718 | 56.74 | +0.11% | 1.68x |
| 8 | VVV/USD | 83.636 | 26.542 | +0.70% | 0.46x |
| 9 | ETH/USD | 82.881 | 1416.7 | +0.07% | 1.25x |
| 10 | XLM/USD | 79.925 | 0.118057 | +0.14% | 2.44x |
| 11 | XRP/USD | 79.603 | 0.76 | +0.35% | 0.80x |
| 12 | XBT/USD | 76.308 | 45398.6 | +0.27% | 1.19x |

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

- Persisted scans: 4483; predictions: 43668; observations: 2709944.
- Matured sampled outcomes across 1/6/24/48h: 128799; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 983 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50030979586 · **Generation:** 4483 · **Legacy run:** 50030979586
**Main quote time:** 2026-12-17T10:31:04.764428+00:00 · **Legacy report time:** 2026-12-17T10:31:42.104585+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 160.1843 | 108.52 | -0.02% | 3.36x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | SUI/USD | 0.5572 | 107.02 | -0.11% | 4.98x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | XLM/USD ⭐ | 0.118057 | 95.02 | +0.14% | 2.44x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | SOL/USD ⭐ | 56.74 | 94.07 | +0.11% | 1.68x | STRONG 92/100 | HIGH 55/100 | Watch |
| 5 | ENA/USD ⭐ | 0.1106 | 93.37 | +0.55% | 1.27x | STRONG 87/100 | HIGH 61/100 | Watch |
| 6 | AAVE/USD | 92.41 | 90.67 | -0.22% | 1.27x | MODERATE 50/100 | HIGH 67/100 | Watch |
| 7 | LINK/USD | 7.44188 | 89.61 | -0.26% | 0.54x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 8 | ETH/USD ⭐ | 1416.7 | 85.73 | +0.07% | 1.25x | STRONG 78/100 | HIGH 62/100 | Watch |
| 9 | ADA/USD | 0.126675 | 82.27 | -0.00% | 0.44x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 10 | VVV/USD | 26.542 | 81.72 | +0.70% | 0.46x | MODERATE 61/100 | VERY_HIGH 82/100 | Watch |
| 11 | XBT/USD ⭐ | 45398.6 | 79.53 | +0.27% | 1.19x | STRONG 85/100 | HIGH 62/100 | Watch |
| 12 | XRP/USD | 0.76 | 79.35 | +0.35% | 0.80x | STRONG 70/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 56.99 | 96.03 | +0.11% | 1.68x | 30899 | STRONG 93/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD ⭐ | 1419.38 | 92.76 | +0.07% | 1.25x | 52423 | STRONG 81/100 | HIGH 62/100 | Watch |
| 3 | XLM/USD ⭐ | 0.11822 | 91.17 | +0.14% | 2.44x | 9070 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | ENA/USD ⭐ | 0.1109 | 86.07 | +0.55% | 1.27x | 7024 | STRONG 83/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD ⭐ | 45485.7 | 85.13 | +0.27% | 1.19x | 198584 | STRONG 88/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XLM/USD, SOL/USD, ENA/USD, ETH/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
