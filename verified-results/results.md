# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T16:18:24.100158+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50334656069
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3c0b50411fbec23d676e203df57564a5532a8692 (atomic ledger/results publication)
**Ledger generation:** 4600 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 27.861 | 109.646 | 93.545 | +6.80% | +0.22% | 2.58x | 7.5 | 2026-12-18T16:18:15.693481+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 65.37 | 89.255 | 85.496 | +4.58% | +0.40% | 1.18x | 3.1 | 2026-12-18T16:18:15.693481+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ETH/USD | 1489.61 | 86.241 | 79.708 | +3.77% | -0.58% | 1.94x | 3.4 | 2026-12-18T16:18:15.693481+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SUI/USD | 0.5762 | 86.025 | 76.094 | +3.26% | -0.29% | 2.14x | 3.5 | 2026-12-18T16:18:15.693481+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.3069 | 85.259 | 75.951 | +3.46% | -0.14% | 2.00x | 6.5 | 2026-12-18T16:18:15.693481+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0467575 | 83.716 | 70.149 | +2.48% | -0.29% | 5.90x | 0.0 | 2026-12-18T16:18:15.693481+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 7 | MON/USD | 0.00849 | 83.533 | 86.255 | +6.52% | +0.47% | 0.49x | 23.6 | 2026-12-18T16:18:15.693481+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | LINK/USD | 7.71702 | 79.745 | 75.550 | +3.59% | -0.89% | 1.87x | 6.2 | 2026-12-18T16:18:15.693481+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ALGO/USD | 0.1044 | 78.271 | 67.697 | +2.29% | -0.89% | 20.53x | 6.7 | 2026-12-18T16:18:15.693481+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XRP/USD | 0.76383 | 63.055 | 56.915 | +0.33% | -0.42% | 1.82x | 0.8 | 2026-12-18T16:18:15.693481+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 11 | TRX/USD | 0.280748 | 61.362 | 47.061 | +0.91% | -0.14% | 3.73x | 1.4 | 2026-12-18T16:18:15.693481+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XBT/USD | 45204.7 | 58.079 | 61.713 | +0.96% | -0.43% | 0.85x | 0.0 | 2026-12-18T16:18:15.693481+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 93.545 | 27.861 | +0.22% | 2.58x |
| 2 | MON/USD | 86.255 | 0.00849 | +0.47% | 0.49x |
| 3 | HYPE/USD | 85.496 | 65.37 | +0.40% | 1.18x |
| 4 | ETH/USD | 79.708 | 1489.61 | -0.58% | 1.94x |
| 5 | SUI/USD | 76.094 | 0.5762 | -0.29% | 2.14x |
| 6 | NEAR/USD | 75.951 | 2.3069 | -0.14% | 2.00x |
| 7 | LINK/USD | 75.550 | 7.71702 | -0.89% | 1.87x |
| 8 | XDG/USD | 70.149 | 0.0467575 | -0.29% | 5.90x |
| 9 | ALGO/USD | 67.697 | 0.1044 | -0.89% | 20.53x |
| 10 | XBT/USD | 61.713 | 45204.7 | -0.43% | 0.85x |
| 11 | XRP/USD | 56.915 | 0.76383 | -0.42% | 1.82x |
| 12 | TRX/USD | 47.061 | 0.280748 | -0.14% | 3.73x |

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

- Persisted scans: 4600; predictions: 45064; observations: 2779939.
- Matured sampled outcomes across 1/6/24/48h: 134604; gap abstentions: 41698. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50334656069 · **Generation:** 4600 · **Legacy run:** 50334656069
**Main quote time:** 2026-12-18T16:18:24.100158+00:00 · **Legacy report time:** 2026-12-18T16:18:57.470108+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 27.861 | 109.65 | +0.22% | 2.58x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 65.37 | 89.25 | +0.40% | 1.18x | STRONG 90/100 | HIGH 62/100 | Watch |
| 3 | ETH/USD | 1489.61 | 86.24 | -0.58% | 1.94x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 4 | SUI/USD | 0.5762 | 86.03 | -0.29% | 2.14x | STRONG 73/100 | HIGH 61/100 | Watch |
| 5 | NEAR/USD | 2.3069 | 85.26 | -0.14% | 2.00x | STRONG 73/100 | HIGH 61/100 | Watch |
| 6 | XDG/USD | 0.0467575 | 83.72 | -0.29% | 5.90x | STRONG 72/100 | HIGH 61/100 | Watch |
| 7 | MON/USD | 0.00849 | 83.53 | +0.47% | 0.49x | MODERATE 62/100 | VERY_HIGH 82/100 | Watch |
| 8 | LINK/USD | 7.71702 | 79.75 | -0.89% | 1.87x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 9 | ALGO/USD | 0.1044 | 78.27 | -0.89% | 20.53x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 10 | XRP/USD | 0.76383 | 63.05 | -0.42% | 1.82x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 11 | TRX/USD | 0.280748 | 61.36 | -0.14% | 3.73x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 12 | XBT/USD | 45204.7 | 58.08 | -0.43% | 0.85x | WEAK 34/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 65.44 | 98.85 | +0.40% | 1.18x | 16602 | STRONG 94/100 | HIGH 62/100 | Watch |
| 2 | VVV/USD ⭐ | 27.873 | 90.40 | +0.22% | 2.58x | 9392 | STRONG 100/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** VVV/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
