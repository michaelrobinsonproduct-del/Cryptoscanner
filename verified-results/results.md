# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T09:09:40.557114+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49759796733
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 10b281b39b586a25d537c2baec19655fa60f5020 (atomic ledger/results publication)
**Ledger generation:** 4362 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 150.7184 | 72.909 | 81.780 | +4.37% | -0.12% | 0.17x | 7.6 | 2026-12-16T09:09:31.866384+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | HYPE/USD | 63.94 | 71.420 | 75.772 | +3.08% | -0.09% | 0.61x | 1.6 | 2026-12-16T09:09:31.866384+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.8171 | 69.831 | 72.672 | +7.80% | -0.12% | 0.78x | 12.3 | 2026-12-16T09:09:31.866384+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | LTC/USD | 41.78 | 69.582 | 73.970 | +2.88% | -0.24% | 0.68x | 2.4 | 2026-12-16T09:09:31.866384+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | VVV/USD | 24.018 | 68.644 | 75.654 | +4.34% | -0.11% | 0.35x | 7.9 | 2026-12-16T09:09:31.866384+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | LINK/USD | 6.95418 | 62.712 | 48.751 | +0.45% | -0.21% | 4.32x | 3.2 | 2026-12-16T09:09:31.866384+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XMR/USD | 355.65 | 61.136 | 62.223 | +1.81% | +0.24% | 0.77x | 11.0 | 2026-12-16T09:09:31.866384+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 8 | DOT/USD | 0.5424 | 60.282 | 46.017 | +1.65% | -0.15% | 9.15x | 1.8 | 2026-12-16T09:09:31.866384+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 9 | SOL/USD | 55.43 | 59.600 | 61.887 | +1.11% | -0.27% | 0.91x | 1.8 | 2026-12-16T09:09:31.866384+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 10 | HBAR/USD | 0.04512 | 54.782 | 40.114 | +0.51% | -0.07% | 6.74x | 4.4 | 2026-12-16T09:09:31.866384+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 11 | BCH/USD | 180.16 | 53.063 | 38.920 | +1.01% | -0.17% | 18.51x | 3.9 | 2026-12-16T09:09:31.866384+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |
| 12 | FARTCOIN/USD | 0.05986 | 48.405 | 55.777 | +2.92% | -0.50% | 0.51x | 10.0 | 2026-12-16T09:09:31.866384+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 81.780 | 150.7184 | -0.12% | 0.17x |
| 2 | HYPE/USD | 75.772 | 63.94 | -0.09% | 0.61x |
| 3 | VVV/USD | 75.654 | 24.018 | -0.11% | 0.35x |
| 4 | LTC/USD | 73.970 | 41.78 | -0.24% | 0.68x |
| 5 | TRUMP/USD | 72.672 | 0.8171 | -0.12% | 0.78x |
| 6 | XMR/USD | 62.223 | 355.65 | +0.24% | 0.77x |
| 7 | SOL/USD | 61.887 | 55.43 | -0.27% | 0.91x |
| 8 | FARTCOIN/USD | 55.777 | 0.05986 | -0.50% | 0.51x |
| 9 | LINK/USD | 48.751 | 6.95418 | -0.21% | 4.32x |
| 10 | DOT/USD | 46.017 | 0.5424 | -0.15% | 9.15x |
| 11 | HBAR/USD | 40.114 | 0.04512 | -0.07% | 6.74x |
| 12 | BCH/USD | 38.920 | 180.16 | -0.17% | 18.51x |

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

- Persisted scans: 4362; predictions: 42238; observations: 2637231.
- Matured sampled outcomes across 1/6/24/48h: 124157; gap abstentions: 39596. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49759796733 · **Generation:** 4362 · **Legacy run:** 49759796733
**Main quote time:** 2026-12-16T09:09:40.557114+00:00 · **Legacy report time:** 2026-12-16T09:10:11.702368+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 150.7184 | 72.91 | -0.12% | 0.17x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 2 | HYPE/USD ⭐ | 63.94 | 71.42 | -0.09% | 0.61x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 3 | TRUMP/USD | 0.8171 | 69.83 | -0.12% | 0.78x | WEAK 35/100 | VERY_HIGH 79/100 | Watch |
| 4 | LTC/USD | 41.78 | 69.58 | -0.24% | 0.68x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 5 | VVV/USD | 24.018 | 68.64 | -0.11% | 0.35x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 6 | LINK/USD | 6.95418 | 62.71 | -0.21% | 4.32x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 7 | XMR/USD | 355.65 | 61.14 | +0.24% | 0.77x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 8 | DOT/USD | 0.5424 | 60.28 | -0.15% | 9.15x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 9 | SOL/USD | 55.43 | 59.60 | -0.27% | 0.91x | WEAK 35/100 | HIGH 68/100 | Watch |
| 10 | HBAR/USD | 0.04512 | 54.78 | -0.07% | 6.74x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 11 | BCH/USD | 180.16 | 53.06 | -0.17% | 18.51x | MODERATE 57/100 | HIGH 66/100 | Watch |
| 12 | FARTCOIN/USD | 0.05986 | 48.41 | -0.50% | 0.51x | WEAK 24/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 63.9 | 86.27 | +0.09% | 1.24x | 16381 | STRONG 78/100 | HIGH 62/100 | Watch |

**Same-run overlap:** HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
