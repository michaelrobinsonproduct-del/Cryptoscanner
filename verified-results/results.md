# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T12:16:51.652005+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50049458522
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a3e7d5e88c751a4dae8b48f2a06488911968987b (atomic ledger/results publication)
**Ledger generation:** 4490 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 590; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1127 | 110.285 | 93.511 | +10.17% | +0.35% | 3.85x | 8.9 | 2026-12-17T12:16:43.457979+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ADA/USD | 0.129957 | 108.941 | 97.690 | +7.89% | +0.79% | 1.73x | 4.6 | 2026-12-17T12:16:43.457979+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | PEPE/USD | 3.877e-06 | 107.929 | 96.136 | +6.72% | -0.64% | 6.01x | 7.7 | 2026-12-17T12:16:43.457979+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ETH/USD | 1436.18 | 101.939 | 94.823 | +5.69% | +0.15% | 1.63x | 0.1 | 2026-12-17T12:16:43.457979+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5641 | 98.778 | 99.113 | +7.06% | -0.18% | 1.06x | 1.8 | 2026-12-17T12:16:43.457979+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 6 | LINK/USD | 7.4741 | 91.747 | 97.738 | +7.45% | +0.24% | 0.28x | 4.5 | 2026-12-17T12:16:43.457979+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XRP/USD | 0.76664 | 90.730 | 87.330 | +4.63% | -0.14% | 1.41x | 0.1 | 2026-12-17T12:16:43.457979+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.03426 | 89.150 | 88.109 | +5.38% | +0.12% | 1.05x | 5.8 | 2026-12-17T12:16:43.457979+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 9 | TAO/USD | 160.8549 | 89.108 | 96.179 | +6.37% | -0.11% | 0.35x | 6.9 | 2026-12-17T12:16:43.457979+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | SOL/USD | 57.08 | 86.980 | 92.000 | +5.41% | +0.12% | 0.44x | 1.8 | 2026-12-17T12:16:43.457979+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0460698 | 81.922 | 77.145 | +4.65% | -0.00% | 1.48x | 0.4 | 2026-12-17T12:16:43.457979+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 12 | VVV/USD | 26.356 | 81.353 | 89.061 | +6.60% | -0.03% | 0.24x | 8.0 | 2026-12-17T12:16:43.457979+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SUI/USD | 99.113 | 0.5641 | -0.18% | 1.06x |
| 2 | LINK/USD | 97.738 | 7.4741 | +0.24% | 0.28x |
| 3 | ADA/USD | 97.690 | 0.129957 | +0.79% | 1.73x |
| 4 | TAO/USD | 96.179 | 160.8549 | -0.11% | 0.35x |
| 5 | PEPE/USD | 96.136 | 3.877e-06 | -0.64% | 6.01x |
| 6 | ETH/USD | 94.823 | 1436.18 | +0.15% | 1.63x |
| 7 | ENA/USD | 93.511 | 0.1127 | +0.35% | 3.85x |
| 8 | SOL/USD | 92.000 | 57.08 | +0.12% | 0.44x |
| 9 | VVV/USD | 89.061 | 26.356 | -0.03% | 0.24x |
| 10 | NIGHT/USD | 88.109 | 0.03426 | +0.12% | 1.05x |
| 11 | XRP/USD | 87.330 | 0.76664 | -0.14% | 1.41x |
| 12 | XDG/USD | 77.145 | 0.0460698 | -0.00% | 1.48x |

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

- Persisted scans: 4490; predictions: 43752; observations: 2714107.
- Matured sampled outcomes across 1/6/24/48h: 129207; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 983 (sampled only; not a success-rate estimate).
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

**Writer:** 50049458522 · **Generation:** 4490 · **Legacy run:** 50049458522
**Main quote time:** 2026-12-17T12:16:51.652005+00:00 · **Legacy report time:** 2026-12-17T12:17:20.411204+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD | 0.1127 | 110.29 | +0.35% | 3.85x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ADA/USD ⭐ | 0.129957 | 108.94 | +0.79% | 1.73x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PEPE/USD | 3.877e-06 | 107.93 | -0.64% | 6.01x | STRONG 80/100 | HIGH 61/100 | Watch |
| 4 | ETH/USD ⭐ | 1436.18 | 101.94 | +0.15% | 1.63x | STRONG 95/100 | HIGH 55/100 | Watch |
| 5 | SUI/USD | 0.5641 | 98.78 | -0.18% | 1.06x | MODERATE 59/100 | HIGH 68/100 | Watch |
| 6 | LINK/USD | 7.4741 | 91.75 | +0.24% | 0.28x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 7 | XRP/USD | 0.76664 | 90.73 | -0.14% | 1.41x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 8 | NIGHT/USD | 0.03426 | 89.15 | +0.12% | 1.05x | STRONG 70/100 | HIGH 62/100 | Watch |
| 9 | TAO/USD | 160.8549 | 89.11 | -0.11% | 0.35x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 10 | SOL/USD | 57.08 | 86.98 | +0.12% | 0.44x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 11 | XDG/USD | 0.0460698 | 81.92 | -0.00% | 1.48x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 12 | VVV/USD | 26.356 | 81.35 | -0.03% | 0.24x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1437.64 | 98.55 | +0.15% | 1.63x | 54242 | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | DOT/USD | 0.5681 | 96.01 | +0.19% | 2.68x | 12466 | STRONG 93/100 | HIGH 55/100 | Watch |
| 3 | ADA/USD ⭐ | 0.130077 | 92.68 | +0.79% | 1.73x | 9814 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ADA/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
