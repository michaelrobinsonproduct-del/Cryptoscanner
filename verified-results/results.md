# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T14:21:29.226746+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50072048744
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b7d1b2a14c5a87191d3986271e4d9afae2b207bc (atomic ledger/results publication)
**Ledger generation:** 4499 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LINK/USD | 7.48727 | 114.728 | 98.757 | +7.64% | +0.19% | 4.74x | 2.5 | 2026-12-17T14:21:20.733004+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | SUI/USD | 0.557 | 107.211 | 94.091 | +5.71% | -0.38% | 4.35x | 1.8 | 2026-12-17T14:21:20.733004+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ADA/USD | 0.127312 | 106.291 | 92.036 | +5.70% | -0.15% | 2.53x | 5.7 | 2026-12-17T14:21:20.733004+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 4 | TAO/USD | 159.598 | 96.622 | 92.508 | +5.54% | -0.13% | 1.48x | 2.6 | 2026-12-17T14:21:20.733004+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ETH/USD | 1441.65 | 96.562 | 97.051 | +6.10% | +0.04% | 0.93x | 1.2 | 2026-12-17T14:21:20.733004+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ENA/USD | 0.1135 | 95.878 | 92.583 | +10.95% | -0.09% | 1.37x | 8.8 | 2026-12-17T14:21:20.733004+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0458278 | 89.295 | 73.298 | +4.10% | +0.20% | 4.87x | 0.4 | 2026-12-17T14:21:20.733004+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XBT/USD | 45264.1 | 81.968 | 75.412 | +2.92% | -0.23% | 1.77x | 0.0 | 2026-12-17T14:21:20.733004+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 9 | PEPE/USD | 3.811e-06 | 81.448 | 87.984 | +4.90% | -0.05% | 0.37x | 2.6 | 2026-12-17T14:21:20.733004+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | VVV/USD | 26.231 | 81.032 | 85.027 | +6.10% | -0.20% | 0.70x | 8.4 | 2026-12-17T14:21:20.733004+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | SOL/USD | 56.81 | 80.904 | 88.505 | +4.91% | -0.11% | 0.29x | 1.8 | 2026-12-17T14:21:20.733004+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XLM/USD | 0.118739 | 79.929 | 84.412 | +4.69% | -0.04% | 0.57x | 4.6 | 2026-12-17T14:21:20.733004+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LINK/USD | 98.757 | 7.48727 | +0.19% | 4.74x |
| 2 | ETH/USD | 97.051 | 1441.65 | +0.04% | 0.93x |
| 3 | SUI/USD | 94.091 | 0.557 | -0.38% | 4.35x |
| 4 | ENA/USD | 92.583 | 0.1135 | -0.09% | 1.37x |
| 5 | TAO/USD | 92.508 | 159.598 | -0.13% | 1.48x |
| 6 | ADA/USD | 92.036 | 0.127312 | -0.15% | 2.53x |
| 7 | SOL/USD | 88.505 | 56.81 | -0.11% | 0.29x |
| 8 | PEPE/USD | 87.984 | 3.811e-06 | -0.05% | 0.37x |
| 9 | VVV/USD | 85.027 | 26.231 | -0.20% | 0.70x |
| 10 | XLM/USD | 84.412 | 0.118739 | -0.04% | 0.57x |
| 11 | XBT/USD | 75.412 | 45264.1 | -0.23% | 1.77x |
| 12 | XDG/USD | 73.298 | 0.0458278 | +0.20% | 4.87x |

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

- Persisted scans: 4499; predictions: 43860; observations: 2719437.
- Matured sampled outcomes across 1/6/24/48h: 129711; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 984 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50072048744 · **Generation:** 4499 · **Legacy run:** 50072048744
**Main quote time:** 2026-12-17T14:21:29.226746+00:00 · **Legacy report time:** 2026-12-17T14:21:56.176060+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD ⭐ | 7.48727 | 114.73 | +0.19% | 4.74x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | SUI/USD | 0.557 | 107.21 | -0.38% | 4.35x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | ADA/USD | 0.127312 | 106.29 | -0.15% | 2.53x | STRONG 80/100 | HIGH 61/100 | Watch |
| 4 | TAO/USD | 159.598 | 96.62 | -0.13% | 1.48x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 5 | ETH/USD | 1441.65 | 96.56 | +0.04% | 0.93x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 6 | ENA/USD | 0.1135 | 95.88 | -0.09% | 1.37x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 7 | XDG/USD ⭐ | 0.0458278 | 89.30 | +0.20% | 4.87x | STRONG 100/100 | HIGH 55/100 | Watch |
| 8 | XBT/USD | 45264.1 | 81.97 | -0.23% | 1.77x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 9 | PEPE/USD | 3.811e-06 | 81.45 | -0.05% | 0.37x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 10 | VVV/USD | 26.231 | 81.03 | -0.20% | 0.70x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 11 | SOL/USD | 56.81 | 80.90 | -0.11% | 0.29x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 12 | XLM/USD | 0.118739 | 79.93 | -0.04% | 0.57x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD ⭐ | 7.48203 | 100.00 | +0.19% | 4.74x | 8927 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XDG/USD ⭐ | 0.0457734 | 100.00 | +0.20% | 4.87x | 9563 | STRONG 100/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LINK/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
