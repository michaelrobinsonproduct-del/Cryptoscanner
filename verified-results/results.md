# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T08:57:04.155574+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47630296909
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 60e0361d9e23b581061cf5e941826eba58b6e681 (atomic ledger/results publication)
**Ledger generation:** 3222 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | INJ/USD | 5.101 | 89.476 | 81.946 | +4.55% | +1.16% | 1.17x | 9.8 | 2026-12-06T08:56:58.101337+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ETH/USD | 1396.2 | 84.808 | 90.974 | +5.14% | +0.07% | 0.35x | 0.1 | 2026-12-06T08:56:58.101337+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | BCH/USD | 167.12 | 81.173 | 83.974 | +5.87% | +0.29% | 0.58x | 7.2 | 2026-12-06T08:56:58.101337+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | LTC/USD | 32.77 | 80.593 | 64.983 | +1.64% | +0.12% | 4.90x | 3.0 | 2026-12-06T08:56:58.101337+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SOL/USD | 58.9 | 76.415 | 83.240 | +4.16% | -0.44% | 0.54x | 1.7 | 2026-12-06T08:56:58.101337+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | UNI/USD | 3.8543 | 74.716 | 73.782 | +2.92% | +0.03% | 1.08x | 3.4 | 2026-12-06T08:56:58.101337+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 7 | TRX/USD | 0.258344 | 72.879 | 58.135 | +1.42% | -0.05% | 2.90x | 1.2 | 2026-12-06T08:56:58.101337+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 8 | BNB/USD | 439.32 | 72.755 | 73.562 | +3.43% | +0.13% | 0.86x | 1.6 | 2026-12-06T08:56:58.101337+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0458399 | 70.251 | 76.095 | +3.03% | -0.29% | 0.56x | 0.3 | 2026-12-06T08:56:58.101337+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | TAO/USD | 148.4428 | 67.193 | 73.414 | +2.99% | -0.01% | 0.38x | 5.1 | 2026-12-06T08:56:58.101337+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | DRV/USD | 0.34813 | 65.364 | 73.397 | +5.63% | -0.01% | 0.20x | 4.6 | 2026-12-06T08:56:58.101337+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 12 | XBT/USD | 43929.7 | 64.768 | 69.661 | +2.10% | +0.05% | 0.49x | 0.0 | 2026-12-06T08:56:58.101337+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 90.974 | 1396.2 | +0.07% | 0.35x |
| 2 | BCH/USD | 83.974 | 167.12 | +0.29% | 0.58x |
| 3 | SOL/USD | 83.240 | 58.9 | -0.44% | 0.54x |
| 4 | INJ/USD | 81.946 | 5.101 | +1.16% | 1.17x |
| 5 | XDG/USD | 76.095 | 0.0458399 | -0.29% | 0.56x |
| 6 | UNI/USD | 73.782 | 3.8543 | +0.03% | 1.08x |
| 7 | BNB/USD | 73.562 | 439.32 | +0.13% | 0.86x |
| 8 | TAO/USD | 73.414 | 148.4428 | -0.01% | 0.38x |
| 9 | DRV/USD | 73.397 | 0.34813 | -0.01% | 0.20x |
| 10 | XBT/USD | 69.661 | 43929.7 | +0.05% | 0.49x |
| 11 | LTC/USD | 64.983 | 32.77 | +0.12% | 4.90x |
| 12 | TRX/USD | 58.135 | 0.258344 | -0.05% | 2.90x |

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

- Persisted scans: 3222; predictions: 29625; observations: 1954100.
- Matured sampled outcomes across 1/6/24/48h: 83000; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 506 (sampled only; not a success-rate estimate).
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

**Writer:** 47630296909 · **Generation:** 3222 · **Legacy run:** 47630296909
**Main quote time:** 2026-12-06T08:57:04.155574+00:00 · **Legacy report time:** 2026-12-06T08:57:40.386652+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 5.101 | 89.48 | +1.16% | 1.17x | STRONG 90/100 | HIGH 62/100 | Watch |
| 2 | ETH/USD | 1396.2 | 84.81 | +0.07% | 0.35x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 3 | BCH/USD | 167.12 | 81.17 | +0.29% | 0.58x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 4 | LTC/USD | 32.77 | 80.59 | +0.12% | 4.90x | STRONG 85/100 | HIGH 55/100 | Watch |
| 5 | SOL/USD | 58.9 | 76.42 | -0.44% | 0.54x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 6 | UNI/USD | 3.8543 | 74.72 | +0.03% | 1.08x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 7 | TRX/USD | 0.258344 | 72.88 | -0.05% | 2.90x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 8 | BNB/USD | 439.32 | 72.75 | +0.13% | 0.86x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 9 | XDG/USD | 0.0458399 | 70.25 | -0.29% | 0.56x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 10 | TAO/USD | 148.4428 | 67.19 | -0.01% | 0.38x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 11 | DRV/USD | 0.34813 | 65.36 | -0.01% | 0.20x | WEAK 38/100 | VERY_HIGH 81/100 | Watch |
| 12 | XBT/USD | 43929.7 | 64.77 | +0.05% | 0.49x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 5.09 | 100.00 | +1.16% | 1.17x | 22934 | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | XMR/USD | 280.19 | 100.00 | +1.58% | 6.29x | 14622 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** INJ/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
