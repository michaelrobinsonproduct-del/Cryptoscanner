# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T14:00:24.486700+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47527542315
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** d97b0ff4283b95ac8c825d184ab464512ec3b8ee (atomic ledger/results publication)
**Ledger generation:** 3132 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 23.02 | 124.903 | 94.345 | +6.48% | +3.11% | 4.33x | 11.3 | 2026-12-05T14:00:16.500433+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | CT/USD | 0.1312 | 86.111 | 60.267 | +5.72% | +2.17% | 3.72x | 22.9 | 2026-12-05T14:00:16.500433+00:00 | Not calibrated | STRONG 88/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | ASTER/USD | 0.36896 | 82.136 | 77.605 | +8.37% | +1.46% | 0.72x | 15.5 | 2026-12-05T14:00:16.500433+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | TON/USD | 0.736 | 78.656 | 78.930 | +7.13% | -0.14% | 1.04x | 13.6 | 2026-12-05T14:00:16.500433+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | USELESS/USD | 0.0732 | 75.876 | 72.474 | +6.96% | +1.77% | 0.46x | 24.6 | 2026-12-05T14:00:16.500433+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | BILL/USD | 0.003379 | 67.806 | 67.603 | +6.26% | +0.03% | 1.01x | 17.8 | 2026-12-05T14:00:16.500433+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | HBAR/USD | 0.04429 | 64.043 | 55.905 | +0.61% | +0.89% | 1.37x | 6.8 | 2026-12-05T14:00:16.500433+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XLM/USD | 0.104752 | 56.889 | 58.902 | +0.97% | +0.66% | 0.47x | 5.8 | 2026-12-05T14:00:16.500433+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | PEPE/USD | 2.81e-06 | 53.210 | 55.177 | +1.04% | +1.37% | 0.12x | 14.2 | 2026-12-05T14:00:16.500433+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | PI/USD | 0.0468 | 47.834 | 45.107 | +2.81% | +1.65% | 0.45x | 10.7 | 2026-12-05T14:00:16.500433+00:00 | Not calibrated | MODERATE 49/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | SKY/USD | 0.04134 | 44.346 | 52.893 | +3.35% | +0.02% | 0.13x | 12.1 | 2026-12-05T14:00:16.500433+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 12 | TRUMP/USD | 0.7057 | 33.866 | 38.553 | +2.39% | +0.31% | 0.37x | 29.9 | 2026-12-05T14:00:16.500433+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 94.345 | 23.02 | +3.11% | 4.33x |
| 2 | TON/USD | 78.930 | 0.736 | -0.14% | 1.04x |
| 3 | ASTER/USD | 77.605 | 0.36896 | +1.46% | 0.72x |
| 4 | USELESS/USD | 72.474 | 0.0732 | +1.77% | 0.46x |
| 5 | BILL/USD | 67.603 | 0.003379 | +0.03% | 1.01x |
| 6 | CT/USD | 60.267 | 0.1312 | +2.17% | 3.72x |
| 7 | XLM/USD | 58.902 | 0.104752 | +0.66% | 0.47x |
| 8 | HBAR/USD | 55.905 | 0.04429 | +0.89% | 1.37x |
| 9 | PEPE/USD | 55.177 | 2.81e-06 | +1.37% | 0.12x |
| 10 | SKY/USD | 52.893 | 0.04134 | +0.02% | 0.13x |
| 11 | PI/USD | 45.107 | 0.0468 | +1.65% | 0.45x |
| 12 | TRUMP/USD | 38.553 | 0.7057 | +0.31% | 0.37x |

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

- Persisted scans: 3132; predictions: 28555; observations: 1899470.
- Matured sampled outcomes across 1/6/24/48h: 79002; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 418 (sampled only; not a success-rate estimate).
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

**Writer:** 47527542315 · **Generation:** 3132 · **Legacy run:** 47527542315
**Main quote time:** 2026-12-05T14:00:24.486700+00:00 · **Legacy report time:** 2026-12-05T14:00:48.973323+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 23.02 | 124.90 | +3.11% | 4.33x | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | CT/USD ⭐ | 0.1312 | 86.11 | +2.17% | 3.72x | STRONG 98/100 | VERY_HIGH 79/100 | Watch |
| 3 | ASTER/USD | 0.36896 | 82.14 | +1.46% | 0.72x | MODERATE 66/100 | VERY_HIGH 76/100 | Watch |
| 4 | TON/USD | 0.736 | 78.66 | -0.14% | 1.04x | WEAK 44/100 | VERY_HIGH 74/100 | Watch |
| 5 | USELESS/USD | 0.0732 | 75.88 | +1.77% | 0.46x | MODERATE 58/100 | VERY_HIGH 82/100 | Watch |
| 6 | BILL/USD | 0.003379 | 67.81 | +0.03% | 1.01x | MODERATE 54/100 | VERY_HIGH 73/100 | Watch |
| 7 | HBAR/USD ⭐ | 0.04429 | 64.04 | +0.89% | 1.37x | STRONG 87/100 | HIGH 55/100 | Watch |
| 8 | XLM/USD | 0.104752 | 56.89 | +0.66% | 0.47x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 9 | PEPE/USD | 2.81e-06 | 53.21 | +1.37% | 0.12x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 10 | PI/USD | 0.0468 | 47.83 | +1.65% | 0.45x | MODERATE 49/100 | EXTREME 88/100 | Do nothing |
| 11 | SKY/USD | 0.04134 | 44.35 | +0.02% | 0.13x | WEAK 37/100 | VERY_HIGH 81/100 | Watch |
| 12 | TRUMP/USD | 0.7057 | 33.87 | +0.31% | 0.37x | WEAK 37/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 23.054 | 100.00 | +3.11% | 4.33x | 16622 | STRONG 100/100 | VERY_HIGH 77/100 | Watch |
| 2 | CT/USD ⭐ | 0.1307 | 81.59 | +2.17% | 3.72x | 2171 | STRONG 100/100 | VERY_HIGH 73/100 | Watch |
| 3 | HBAR/USD ⭐ | 0.04424 | 48.57 | +0.89% | 1.37x | 33621 | STRONG 79/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD, CT/USD, HBAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
