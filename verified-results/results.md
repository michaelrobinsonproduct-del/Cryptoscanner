# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T11:30:55.322252+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51777439682
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 74e1a626373dfdeee8f6cdffae0976d0f0184802 (atomic ledger/results publication)
**Ledger generation:** 5372 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03876 | 92.673 | 88.157 | +6.75% | +0.15% | 1.37x | 2.6 | 2026-12-25T11:30:49.312926+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 2 | BAT/USD | 0.06837 | 81.793 | 69.411 | +9.16% | -0.52% | 6.56x | 17.5 | 2026-12-25T11:30:49.312926+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.6981 | 74.611 | 71.230 | +6.06% | +0.29% | 1.19x | 28.4 | 2026-12-25T11:30:49.312926+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | JTO/USD | 0.18231 | 72.548 | 69.255 | +10.15% | +0.81% | 0.93x | 14.3 | 2026-12-25T11:30:49.312926+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 5 | ETH/USD | 1603.53 | 69.629 | 74.312 | +2.76% | -0.00% | 0.53x | 0.1 | 2026-12-25T11:30:49.312926+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XRP/USD | 0.82491 | 67.570 | 66.953 | +1.79% | +0.10% | 1.01x | 1.1 | 2026-12-25T11:30:49.312926+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XBT/USD | 50198.1 | 65.705 | 69.438 | +2.06% | +0.16% | 0.54x | 0.0 | 2026-12-25T11:30:49.312926+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5963 | 61.933 | 69.762 | +2.23% | +0.02% | 0.21x | 1.7 | 2026-12-25T11:30:49.312926+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0507526 | 60.415 | 61.678 | +1.15% | +0.09% | 0.83x | 2.8 | 2026-12-25T11:30:49.312926+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 10 | AERO/USD | 0.4251 | 59.791 | 64.337 | +5.56% | -0.26% | 0.67x | 14.1 | 2026-12-25T11:30:49.312926+00:00 | Not calibrated | WEAK 30/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | SOL/USD | 62.25 | 58.932 | 66.323 | +1.73% | +0.13% | 0.20x | 1.6 | 2026-12-25T11:30:49.312926+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | CC/USD | 0.08371 | 58.284 | 47.250 | +1.47% | -0.13% | 2.17x | 1.2 | 2026-12-25T11:30:49.312926+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 88.157 | 0.03876 | +0.15% | 1.37x |
| 2 | ETH/USD | 74.312 | 1603.53 | -0.00% | 0.53x |
| 3 | DGAI/USD | 71.230 | 0.6981 | +0.29% | 1.19x |
| 4 | SUI/USD | 69.762 | 0.5963 | +0.02% | 0.21x |
| 5 | XBT/USD | 69.438 | 50198.1 | +0.16% | 0.54x |
| 6 | BAT/USD | 69.411 | 0.06837 | -0.52% | 6.56x |
| 7 | JTO/USD | 69.255 | 0.18231 | +0.81% | 0.93x |
| 8 | XRP/USD | 66.953 | 0.82491 | +0.10% | 1.01x |
| 9 | SOL/USD | 66.323 | 62.25 | +0.13% | 0.20x |
| 10 | AERO/USD | 64.337 | 0.4251 | -0.26% | 0.67x |
| 11 | XDG/USD | 61.678 | 0.0507526 | +0.09% | 0.83x |
| 12 | CC/USD | 47.250 | 0.08371 | -0.13% | 2.17x |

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

- Persisted scans: 5372; predictions: 52162; observations: 3244126.
- Matured sampled outcomes across 1/6/24/48h: 155222; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51777439682 · **Generation:** 5372 · **Legacy run:** 51777439682
**Main quote time:** 2026-12-25T11:30:55.322252+00:00 · **Legacy report time:** 2026-12-25T11:31:19.197112+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03876 | 92.67 | +0.15% | 1.37x | STRONG 91/100 | HIGH 55/100 | Watch |
| 2 | BAT/USD | 0.06837 | 81.79 | -0.52% | 6.56x | MODERATE 66/100 | VERY_HIGH 72/100 | Watch |
| 3 | DGAI/USD ⭐ | 0.6981 | 74.61 | +0.29% | 1.19x | STRONG 72/100 | VERY_HIGH 74/100 | Watch |
| 4 | JTO/USD | 0.18231 | 72.55 | +0.81% | 0.93x | MODERATE 61/100 | VERY_HIGH 80/100 | Watch |
| 5 | ETH/USD | 1603.53 | 69.63 | -0.00% | 0.53x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 6 | XRP/USD ⭐ | 0.82491 | 67.57 | +0.10% | 1.01x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 7 | XBT/USD | 50198.1 | 65.71 | +0.16% | 0.54x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 8 | SUI/USD | 0.5963 | 61.93 | +0.02% | 0.21x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 9 | XDG/USD | 0.0507526 | 60.42 | +0.09% | 0.83x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 10 | AERO/USD | 0.4251 | 59.79 | -0.26% | 0.67x | WEAK 30/100 | EXTREME 87/100 | Do nothing |
| 11 | SOL/USD | 62.25 | 58.93 | +0.13% | 0.20x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 12 | CC/USD | 0.08371 | 58.28 | -0.13% | 2.17x | MODERATE 59/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03875 | 90.11 | +0.15% | 1.37x | 17884 | STRONG 90/100 | HIGH 55/100 | Watch |
| 2 | DGAI/USD ⭐ | 0.69812 | 79.46 | +0.29% | 1.19x | 43365 | STRONG 75/100 | VERY_HIGH 74/100 | Watch |
| 3 | PEPE/USD | 4.028e-06 | 79.14 | +0.22% | 1.64x | 4291 | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.82504 | 72.51 | +0.10% | 1.01x | 52695 | STRONG 71/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NIGHT/USD, DGAI/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
