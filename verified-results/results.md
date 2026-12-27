# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T18:01:36.862964+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52148295298
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 91682709841ad6d86966429431a74561cb2cbee8 (atomic ledger/results publication)
**Ledger generation:** 5594 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003469 | 99.821 | 76.044 | +10.87% | +1.76% | 5.58x | 11.5 | 2026-12-27T18:01:30.344377+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 826.89 | 94.100 | 72.345 | +2.89% | +1.35% | 2.53x | 5.8 | 2026-12-27T18:01:30.344377+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1609.23 | 86.155 | 67.650 | +1.97% | +0.70% | 14.57x | 2.3 | 2026-12-27T18:01:30.344377+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | NIGHT/USD | 0.04023 | 85.686 | 74.507 | +4.93% | +0.43% | 1.90x | 5.0 | 2026-12-27T18:01:30.344377+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XBT/USD | 50115 | 83.679 | 66.590 | +1.66% | +0.42% | 5.89x | 0.0 | 2026-12-27T18:01:30.344377+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | SOL/USD | 60.92 | 83.342 | 65.041 | +1.67% | +0.66% | 2.84x | 3.3 | 2026-12-27T18:01:30.344377+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | HYPE/USD | 70.31 | 74.400 | 54.083 | +1.18% | +1.06% | 8.12x | 4.3 | 2026-12-27T18:01:30.344377+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | XMR/USD | 398.71 | 65.879 | 63.490 | +2.47% | -0.09% | 1.28x | 17.6 | 2026-12-27T18:01:30.344377+00:00 | Not calibrated | WEAK 38/100 | HIGH 67/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5763 | 65.476 | 47.249 | +1.07% | +0.65% | 33.72x | 5.2 | 2026-12-27T18:01:30.344377+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 10 | HBAR/USD | 0.0475 | 63.403 | 45.007 | +2.06% | +0.68% | 7.21x | 4.2 | 2026-12-27T18:01:30.344377+00:00 | Not calibrated | STRONG 87/100 | HIGH 60/100 | Watch | WATCH |
| 11 | UNI/USD | 4.622 | 60.752 | 52.461 | +1.72% | +0.77% | 1.44x | 8.0 | 2026-12-27T18:01:30.344377+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0490432 | 58.120 | 40.120 | +0.36% | +0.60% | 14.09x | 1.1 | 2026-12-27T18:01:30.344377+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 76.044 | 0.003469 | +1.76% | 5.58x |
| 2 | NIGHT/USD | 74.507 | 0.04023 | +0.43% | 1.90x |
| 3 | ZEC/USD | 72.345 | 826.89 | +1.35% | 2.53x |
| 4 | ETH/USD | 67.650 | 1609.23 | +0.70% | 14.57x |
| 5 | XBT/USD | 66.590 | 50115 | +0.42% | 5.89x |
| 6 | SOL/USD | 65.041 | 60.92 | +0.66% | 2.84x |
| 7 | XMR/USD | 63.490 | 398.71 | -0.09% | 1.28x |
| 8 | HYPE/USD | 54.083 | 70.31 | +1.06% | 8.12x |
| 9 | UNI/USD | 52.461 | 4.622 | +0.77% | 1.44x |
| 10 | SUI/USD | 47.249 | 0.5763 | +0.65% | 33.72x |
| 11 | HBAR/USD | 45.007 | 0.0475 | +0.68% | 7.21x |
| 12 | XDG/USD | 40.120 | 0.0490432 | +0.60% | 14.09x |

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

- Persisted scans: 5594; predictions: 54000; observations: 3378071.
- Matured sampled outcomes across 1/6/24/48h: 163800; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52148295298 · **Generation:** 5594 · **Legacy run:** 52148295298
**Main quote time:** 2026-12-27T18:01:36.862964+00:00 · **Legacy report time:** 2026-12-27T18:02:04.292819+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003469 | 99.82 | +1.76% | 5.58x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 826.89 | 94.10 | +1.35% | 2.53x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1609.23 | 86.16 | +0.70% | 14.57x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | NIGHT/USD ⭐ | 0.04023 | 85.69 | +0.43% | 1.90x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD ⭐ | 50115 | 83.68 | +0.42% | 5.89x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | SOL/USD ⭐ | 60.92 | 83.34 | +0.66% | 2.84x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | HYPE/USD ⭐ | 70.31 | 74.40 | +1.06% | 8.12x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | XMR/USD | 398.71 | 65.88 | -0.09% | 1.28x | WEAK 38/100 | HIGH 67/100 | Watch |
| 9 | SUI/USD | 0.5763 | 65.48 | +0.65% | 33.72x | STRONG 88/100 | HIGH 55/100 | Watch |
| 10 | HBAR/USD | 0.0475 | 63.40 | +0.68% | 7.21x | STRONG 87/100 | HIGH 60/100 | Watch |
| 11 | UNI/USD ⭐ | 4.622 | 60.75 | +0.77% | 1.44x | STRONG 85/100 | HIGH 55/100 | Watch |
| 12 | XDG/USD | 0.0490432 | 58.12 | +0.60% | 14.09x | STRONG 84/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04025 | 87.45 | +0.43% | 1.90x | 26617 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.003459 | 87.35 | +1.76% | 5.58x | 3980 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1609.11 | 85.54 | +0.70% | 14.57x | 30232 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XBT/USD ⭐ | 50143 | 81.78 | +0.42% | 5.89x | 115197 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ZEC/USD ⭐ | 825.67 | 81.75 | +1.35% | 2.53x | 16060 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | SOL/USD ⭐ | 60.99 | 79.50 | +0.66% | 2.84x | 23087 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | HYPE/USD ⭐ | 70.29 | 67.09 | +1.06% | 8.12x | 5198 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 8 | XRP/USD | 0.80678 | 65.25 | +0.63% | 2.88x | 15107 | STRONG 88/100 | HIGH 55/100 | Watch |
| 9 | UNI/USD ⭐ | 4.628 | 62.87 | +0.77% | 1.44x | 6646 | STRONG 86/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PUMP/USD, ZEC/USD, ETH/USD, NIGHT/USD, XBT/USD, SOL/USD, HYPE/USD, UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
