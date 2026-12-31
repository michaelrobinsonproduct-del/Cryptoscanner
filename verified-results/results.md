# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T22:11:17.593575+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53045607458
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 881797c88936db7489b5dbb108beb0e1977d578f (atomic ledger/results publication)
**Ledger generation:** 6090 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 70.79 | 115.851 | 99.294 | +6.98% | +0.31% | 10.42x | 1.4 | 2026-12-31T22:11:11.054473+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PUMP/USD | 0.003733 | 110.762 | 92.391 | +7.21% | +0.67% | 4.44x | 10.7 | 2026-12-31T22:11:11.054473+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | CC/USD | 0.10236 | 103.767 | 90.687 | +5.17% | +0.76% | 1.93x | 1.0 | 2026-12-31T22:11:11.054473+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | TX/USD | 0.00053 | 94.332 | 54.332 | +6.00% | +15.85% | 7.52x | 37.7 | 2026-12-31T22:11:11.054473+00:00 | Not calibrated | STRONG 87/100 | EXTREME 89/100 | Do nothing | WATCH |
| 5 | STRK/USD | 0.07719 | 94.332 | 80.836 | +4.89% | +1.12% | 1.79x | 16.8 | 2026-12-31T22:11:11.054473+00:00 | Not calibrated | STRONG 87/100 | HIGH 61/100 | Consider small entry | WATCH |
| 6 | ZEC/USD | 1028.9 | 83.762 | 91.285 | +5.70% | +0.00% | 0.25x | 7.3 | 2026-12-31T22:11:11.054473+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.74716 | 73.401 | 67.128 | +4.25% | +1.02% | 1.12x | 15.3 | 2026-12-31T22:11:11.054473+00:00 | Not calibrated | MODERATE 67/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ACU/USD | 0.1095 | 67.414 | 57.834 | +4.19% | -1.08% | 3.64x | 9.1 | 2026-12-31T22:11:11.054473+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | W/USD | 0.006212 | 63.250 | 44.520 | +2.98% | +0.75% | 9.38x | 14.5 | 2026-12-31T22:11:11.054473+00:00 | Not calibrated | STRONG 82/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | ETH/USD | 1600.39 | 58.564 | 57.528 | +0.37% | +0.50% | 0.86x | 0.1 | 2026-12-31T22:11:11.054473+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XMR/USD | 398.09 | 50.189 | 50.689 | +0.41% | +0.58% | 0.66x | 2.0 | 2026-12-31T22:11:11.054473+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | PAXG/USD | 3553.05 | 42.102 | 49.355 | +1.31% | -0.02% | 0.29x | 2.0 | 2026-12-31T22:11:11.054473+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 99.294 | 70.79 | +0.31% | 10.42x |
| 2 | PUMP/USD | 92.391 | 0.003733 | +0.67% | 4.44x |
| 3 | ZEC/USD | 91.285 | 1028.9 | +0.00% | 0.25x |
| 4 | CC/USD | 90.687 | 0.10236 | +0.76% | 1.93x |
| 5 | STRK/USD | 80.836 | 0.07719 | +1.12% | 1.79x |
| 6 | DGAI/USD | 67.128 | 0.74716 | +1.02% | 1.12x |
| 7 | ACU/USD | 57.834 | 0.1095 | -1.08% | 3.64x |
| 8 | ETH/USD | 57.528 | 1600.39 | +0.50% | 0.86x |
| 9 | TX/USD | 54.332 | 0.00053 | +15.85% | 7.52x |
| 10 | XMR/USD | 50.689 | 398.09 | +0.58% | 0.66x |
| 11 | PAXG/USD | 49.355 | 3553.05 | -0.02% | 0.29x |
| 12 | W/USD | 44.520 | 0.006212 | +0.75% | 9.38x |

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

- Persisted scans: 6090; predictions: 59048; observations: 3677996.
- Matured sampled outcomes across 1/6/24/48h: 182477; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1324 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53045607458 · **Generation:** 6090 · **Legacy run:** 53045607458
**Main quote time:** 2026-12-31T22:11:17.593575+00:00 · **Legacy report time:** 2026-12-31T22:11:59.164436+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 70.79 | 115.85 | +0.31% | 10.42x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.003733 | 110.76 | +0.67% | 4.44x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | CC/USD ⭐ | 0.10236 | 103.77 | +0.76% | 1.93x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | TX/USD ⭐ | 0.00053 | 94.33 | +15.85% | 7.52x | STRONG 97/100 | EXTREME 89/100 | Do nothing |
| 5 | STRK/USD ⭐ | 0.07719 | 94.33 | +1.12% | 1.79x | STRONG 97/100 | HIGH 61/100 | Consider small entry |
| 6 | ZEC/USD | 1028.9 | 83.76 | +0.00% | 0.25x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 7 | DGAI/USD ⭐ | 0.74716 | 73.40 | +1.02% | 1.12x | STRONG 77/100 | HIGH 68/100 | Watch |
| 8 | ACU/USD | 0.1095 | 67.41 | -1.08% | 3.64x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 9 | W/USD | 0.006212 | 63.25 | +0.75% | 9.38x | STRONG 82/100 | VERY_HIGH 73/100 | Watch |
| 10 | ETH/USD | 1600.39 | 58.56 | +0.50% | 0.86x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 11 | XMR/USD | 398.09 | 50.19 | +0.58% | 0.66x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 12 | PAXG/USD | 3553.05 | 42.10 | -0.02% | 0.29x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 70.91 | 100.00 | +0.31% | 10.42x | 19101 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.003742 | 93.69 | +0.67% | 4.44x | 8220 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | CC/USD ⭐ | 0.10227 | 92.29 | +0.76% | 1.93x | 21930 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | STRK/USD ⭐ | 0.07748 | 91.52 | +1.12% | 1.79x | 17956 | STRONG 96/100 | HIGH 61/100 | Consider small entry |
| 5 | TX/USD ⭐ | 0.000527 | 86.72 | +15.85% | 7.52x | 4702 | STRONG 93/100 | EXTREME 89/100 | Do nothing |
| 6 | DGAI/USD ⭐ | 0.7477 | 82.55 | +1.02% | 1.12x | 41686 | STRONG 76/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** HYPE/USD, PUMP/USD, CC/USD, TX/USD, STRK/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
