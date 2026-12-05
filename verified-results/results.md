# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T20:35:52.151999+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47565702681
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** c36c323b8b3bf60d0bcaedfc46bf2f1cd0f75543 (atomic ledger/results publication)
**Ledger generation:** 3163 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HBAR/USD | 0.04629 | 99.040 | 88.937 | +5.16% | +0.24% | 1.89x | 4.3 | 2026-12-05T20:35:45.192400+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 23.334 | 97.591 | 98.929 | +7.93% | -2.28% | 2.01x | 2.1 | 2026-12-05T20:35:45.192400+00:00 | Not calibrated | STRONG 79/100 | HIGH 65/100 | Do nothing | WATCH |
| 3 | PEPE/USD | 2.993e-06 | 92.800 | 98.331 | +7.62% | -0.07% | 0.48x | 3.3 | 2026-12-05T20:35:45.192400+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | XLM/USD | 0.108756 | 83.380 | 87.591 | +4.83% | +0.25% | 0.45x | 2.5 | 2026-12-05T20:35:45.192400+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | PIEVERSE/USD | 2.9291 | 77.666 | 58.709 | +5.74% | +0.79% | 2.50x | 28.0 | 2026-12-05T20:35:45.192400+00:00 | Not calibrated | STRONG 84/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | CT/USD | 0.1368 | 73.032 | 73.366 | +10.23% | -0.44% | 1.18x | 7.3 | 2026-12-05T20:35:45.192400+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | TRUMP/USD | 0.7431 | 71.031 | 78.532 | +7.82% | -0.81% | 0.66x | 5.4 | 2026-12-05T20:35:45.192400+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 8 | CC/USD | 0.06643 | 69.474 | 66.420 | +2.91% | -0.09% | 1.35x | 7.5 | 2026-12-05T20:35:45.192400+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ENA/USD | 0.0875 | 58.609 | 69.874 | +2.94% | -0.68% | 0.21x | 11.4 | 2026-12-05T20:35:45.192400+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | SUI/USD | 0.5573 | 50.189 | 57.257 | +0.45% | -0.41% | 0.50x | 1.8 | 2026-12-05T20:35:45.192400+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | UNI/USD | 3.7307 | 47.367 | 54.042 | +0.32% | -0.10% | 0.38x | 6.4 | 2026-12-05T20:35:45.192400+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | SEI/USD | 0.02873 | 29.527 | 32.228 | +0.31% | -0.21% | 0.83x | 10.4 | 2026-12-05T20:35:45.192400+00:00 | Not calibrated | WEAK 15/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 98.929 | 23.334 | -2.28% | 2.01x |
| 2 | PEPE/USD | 98.331 | 2.993e-06 | -0.07% | 0.48x |
| 3 | HBAR/USD | 88.937 | 0.04629 | +0.24% | 1.89x |
| 4 | XLM/USD | 87.591 | 0.108756 | +0.25% | 0.45x |
| 5 | TRUMP/USD | 78.532 | 0.7431 | -0.81% | 0.66x |
| 6 | CT/USD | 73.366 | 0.1368 | -0.44% | 1.18x |
| 7 | ENA/USD | 69.874 | 0.0875 | -0.68% | 0.21x |
| 8 | CC/USD | 66.420 | 0.06643 | -0.09% | 1.35x |
| 9 | PIEVERSE/USD | 58.709 | 2.9291 | +0.79% | 2.50x |
| 10 | SUI/USD | 57.257 | 0.5573 | -0.41% | 0.50x |
| 11 | UNI/USD | 54.042 | 3.7307 | -0.10% | 0.38x |
| 12 | SEI/USD | 32.228 | 0.02873 | -0.21% | 0.83x |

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

- Persisted scans: 3163; predictions: 28919; observations: 1918287.
- Matured sampled outcomes across 1/6/24/48h: 80443; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 432 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47565702681 · **Generation:** 3163 · **Legacy run:** 47565702681
**Main quote time:** 2026-12-05T20:35:52.151999+00:00 · **Legacy report time:** 2026-12-05T20:36:22.569050+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HBAR/USD ⭐ | 0.04629 | 99.04 | +0.24% | 1.89x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD | 23.334 | 97.59 | -2.28% | 2.01x | STRONG 79/100 | HIGH 65/100 | Do nothing |
| 3 | PEPE/USD | 2.993e-06 | 92.80 | -0.07% | 0.48x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 4 | XLM/USD | 0.108756 | 83.38 | +0.25% | 0.45x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 5 | PIEVERSE/USD | 2.9291 | 77.67 | +0.79% | 2.50x | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 6 | CT/USD | 0.1368 | 73.03 | -0.44% | 1.18x | MODERATE 47/100 | VERY_HIGH 73/100 | Watch |
| 7 | TRUMP/USD | 0.7431 | 71.03 | -0.81% | 0.66x | WEAK 41/100 | VERY_HIGH 81/100 | Watch |
| 8 | CC/USD | 0.06643 | 69.47 | -0.09% | 1.35x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 9 | ENA/USD | 0.0875 | 58.61 | -0.68% | 0.21x | WEAK 29/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | SUI/USD | 0.5573 | 50.19 | -0.41% | 0.50x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | UNI/USD | 3.7307 | 47.37 | -0.10% | 0.38x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | SEI/USD | 0.02873 | 29.53 | -0.21% | 0.83x | WEAK 15/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HBAR/USD ⭐ | 0.04633 | 91.33 | +0.24% | 1.89x | 34975 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** HBAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
