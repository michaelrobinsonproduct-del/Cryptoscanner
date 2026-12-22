# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T21:13:43.985168+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51169480616
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c48a866568bf799b155f2e9e1ec8a9682480be60 (atomic ledger/results publication)
**Ledger generation:** 5068 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0506741 | 115.579 | 96.958 | +6.25% | +0.72% | 3.35x | 3.6 | 2026-12-22T21:13:35.356684+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 68.79 | 101.573 | 90.976 | +5.55% | +1.37% | 1.38x | 5.8 | 2026-12-22T21:13:35.356684+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | VVV/USD | 30.458 | 99.066 | 82.061 | +4.64% | +0.40% | 2.55x | 9.9 | 2026-12-22T21:13:35.356684+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ALGO/USD | 0.10548 | 96.299 | 94.786 | +9.43% | -0.22% | 1.26x | 10.4 | 2026-12-22T21:13:35.356684+00:00 | Not calibrated | MODERATE 53/100 | HIGH 67/100 | Watch | WATCH |
| 5 | XBT/USD | 47385 | 92.507 | 89.889 | +5.31% | +0.49% | 1.02x | 4.5 | 2026-12-22T21:13:35.356684+00:00 | Not calibrated | STRONG 81/100 | HIGH 62/100 | Watch | WATCH |
| 6 | OP/USD | 0.06319 | 90.431 | 72.046 | +8.20% | +0.68% | 5.21x | 7.9 | 2026-12-22T21:13:35.356684+00:00 | Not calibrated | STRONG 100/100 | HIGH 67/100 | Consider small entry | WATCH |
| 7 | LTC/USD | 43.27 | 88.201 | 76.800 | +3.86% | +0.02% | 2.13x | 6.9 | 2026-12-22T21:13:35.356684+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5707 | 81.313 | 67.644 | +2.06% | +0.16% | 2.29x | 3.5 | 2026-12-22T21:13:35.356684+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ONDO/USD | 0.15638 | 80.420 | 91.442 | +5.89% | -0.72% | 0.26x | 9.6 | 2026-12-22T21:13:35.356684+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XRP/USD | 0.7739 | 79.145 | 72.082 | +2.69% | +0.70% | 1.36x | 3.5 | 2026-12-22T21:13:35.356684+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 11 | SOL/USD | 60.14 | 78.383 | 79.539 | +3.74% | +0.40% | 0.68x | 3.3 | 2026-12-22T21:13:35.356684+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ETH/USD | 1529.92 | 78.193 | 75.082 | +2.97% | +0.41% | 1.10x | 1.4 | 2026-12-22T21:13:35.356684+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDG/USD | 96.958 | 0.0506741 | +0.72% | 3.35x |
| 2 | ALGO/USD | 94.786 | 0.10548 | -0.22% | 1.26x |
| 3 | ONDO/USD | 91.442 | 0.15638 | -0.72% | 0.26x |
| 4 | HYPE/USD | 90.976 | 68.79 | +1.37% | 1.38x |
| 5 | XBT/USD | 89.889 | 47385 | +0.49% | 1.02x |
| 6 | VVV/USD | 82.061 | 30.458 | +0.40% | 2.55x |
| 7 | SOL/USD | 79.539 | 60.14 | +0.40% | 0.68x |
| 8 | LTC/USD | 76.800 | 43.27 | +0.02% | 2.13x |
| 9 | ETH/USD | 75.082 | 1529.92 | +0.41% | 1.10x |
| 10 | XRP/USD | 72.082 | 0.7739 | +0.70% | 1.36x |
| 11 | OP/USD | 72.046 | 0.06319 | +0.68% | 5.21x |
| 12 | SUI/USD | 67.644 | 0.5707 | +0.16% | 2.29x |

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

- Persisted scans: 5068; predictions: 49441; observations: 3061218.
- Matured sampled outcomes across 1/6/24/48h: 144445; gap abstentions: 49260. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1010 (sampled only; not a success-rate estimate).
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

**Writer:** 51169480616 · **Generation:** 5068 · **Legacy run:** 51169480616
**Main quote time:** 2026-12-22T21:13:43.985168+00:00 · **Legacy report time:** 2026-12-22T21:14:27.281909+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0506741 | 115.58 | +0.72% | 3.35x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 68.79 | 101.57 | +1.37% | 1.38x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | VVV/USD ⭐ | 30.458 | 99.07 | +0.40% | 2.55x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ALGO/USD | 0.10548 | 96.30 | -0.22% | 1.26x | MODERATE 53/100 | HIGH 67/100 | Watch |
| 5 | XBT/USD ⭐ | 47385 | 92.51 | +0.49% | 1.02x | STRONG 91/100 | HIGH 62/100 | Watch |
| 6 | OP/USD | 0.06319 | 90.43 | +0.68% | 5.21x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 7 | LTC/USD | 43.27 | 88.20 | +0.02% | 2.13x | STRONG 89/100 | HIGH 55/100 | Watch |
| 8 | SUI/USD | 0.5707 | 81.31 | +0.16% | 2.29x | STRONG 86/100 | HIGH 55/100 | Watch |
| 9 | ONDO/USD | 0.15638 | 80.42 | -0.72% | 0.26x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 10 | XRP/USD ⭐ | 0.7739 | 79.14 | +0.70% | 1.36x | STRONG 95/100 | HIGH 55/100 | Watch |
| 11 | SOL/USD | 60.14 | 78.38 | +0.40% | 0.68x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 12 | ETH/USD ⭐ | 1529.92 | 78.19 | +0.41% | 1.10x | STRONG 84/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.050705 | 100.00 | +0.72% | 3.35x | 7633 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 47469.5 | 99.01 | +0.49% | 1.02x | 163658 | STRONG 95/100 | HIGH 62/100 | Watch |
| 3 | HYPE/USD ⭐ | 68.83 | 96.89 | +1.37% | 1.38x | 10960 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | VVV/USD ⭐ | 30.468 | 92.11 | +0.40% | 2.55x | 7559 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 5 | ETH/USD ⭐ | 1532.77 | 89.14 | +0.41% | 1.10x | 47144 | STRONG 90/100 | HIGH 62/100 | Watch |
| 6 | XRP/USD ⭐ | 0.77495 | 86.63 | +0.70% | 1.36x | 31572 | STRONG 98/100 | HIGH 55/100 | Watch |
| 7 | XLM/USD | 0.11458 | 79.61 | +0.60% | 2.03x | 6212 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 8 | DGAI/USD | 0.73176 | 77.36 | +0.09% | 1.10x | 41654 | MODERATE 54/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** XDG/USD, HYPE/USD, VVV/USD, XBT/USD, XRP/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
