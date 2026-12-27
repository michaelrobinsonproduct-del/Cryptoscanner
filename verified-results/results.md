# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T12:25:54.818450+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52107509119
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0720244dde4dc1cf3c4403d3606a3117974d17a3 (atomic ledger/results publication)
**Ledger generation:** 5571 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1591.16 | 74.216 | 60.753 | +0.83% | -0.31% | 3.81x | 0.1 | 2026-12-27T12:25:46.559329+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.10807 | 71.383 | 60.780 | +1.80% | -0.88% | 2.77x | 1.9 | 2026-12-27T12:25:46.559329+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | LTC/USD | 42.67 | 67.053 | 51.350 | +1.16% | +0.14% | 4.21x | 4.7 | 2026-12-27T12:25:46.559329+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SUI/USD | 0.5744 | 58.470 | 46.183 | +0.74% | -0.23% | 2.34x | 1.7 | 2026-12-27T12:25:46.559329+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 49768.3 | 57.579 | 61.666 | +0.95% | -0.22% | 0.70x | 0.0 | 2026-12-27T12:25:46.559329+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | UNI/USD | 4.665 | 53.869 | 59.318 | +2.66% | +0.10% | 0.41x | 1.7 | 2026-12-27T12:25:46.559329+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | TAO/USD | 186.4606 | 53.372 | 53.908 | +0.41% | +0.23% | 0.83x | 7.9 | 2026-12-27T12:25:46.559329+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.03889 | 51.371 | 48.158 | +1.43% | -0.38% | 1.51x | 2.6 | 2026-12-27T12:25:46.559329+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SOL/USD | 60.33 | 50.013 | 58.961 | +0.68% | -0.25% | 0.23x | 1.7 | 2026-12-27T12:25:46.559329+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | USELESS/USD | 0.12522 | 45.475 | 32.027 | +0.30% | -0.31% | 7.10x | 11.2 | 2026-12-27T12:25:46.559329+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 11 | CC/USD | 0.0909 | 35.250 | 35.116 | +0.69% | +0.02% | 1.00x | 6.6 | 2026-12-27T12:25:46.559329+00:00 | Not calibrated | WEAK 43/100 | HIGH 67/100 | Watch | WATCH |
| 12 | AAVE/USD | 95.57 | 31.677 | 35.438 | +0.70% | +0.13% | 0.56x | 3.1 | 2026-12-27T12:25:46.559329+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 61.666 | 49768.3 | -0.22% | 0.70x |
| 2 | ALGO/USD | 60.780 | 0.10807 | -0.88% | 2.77x |
| 3 | ETH/USD | 60.753 | 1591.16 | -0.31% | 3.81x |
| 4 | UNI/USD | 59.318 | 4.665 | +0.10% | 0.41x |
| 5 | SOL/USD | 58.961 | 60.33 | -0.25% | 0.23x |
| 6 | TAO/USD | 53.908 | 186.4606 | +0.23% | 0.83x |
| 7 | LTC/USD | 51.350 | 42.67 | +0.14% | 4.21x |
| 8 | NIGHT/USD | 48.158 | 0.03889 | -0.38% | 1.51x |
| 9 | SUI/USD | 46.183 | 0.5744 | -0.23% | 2.34x |
| 10 | AAVE/USD | 35.438 | 95.57 | +0.13% | 0.56x |
| 11 | CC/USD | 35.116 | 0.0909 | +0.02% | 1.00x |
| 12 | USELESS/USD | 32.027 | 0.12522 | -0.31% | 7.10x |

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

- Persisted scans: 5571; predictions: 53728; observations: 3364179.
- Matured sampled outcomes across 1/6/24/48h: 162823; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52107509119 · **Generation:** 5571 · **Legacy run:** 52107509119
**Main quote time:** 2026-12-27T12:25:54.818450+00:00 · **Legacy report time:** 2026-12-27T12:26:18.105488+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1591.16 | 74.22 | -0.31% | 3.81x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | ALGO/USD | 0.10807 | 71.38 | -0.88% | 2.77x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | LTC/USD ⭐ | 42.67 | 67.05 | +0.14% | 4.21x | STRONG 89/100 | HIGH 55/100 | Watch |
| 4 | SUI/USD | 0.5744 | 58.47 | -0.23% | 2.34x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 49768.3 | 57.58 | -0.22% | 0.70x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | UNI/USD | 4.665 | 53.87 | +0.10% | 0.41x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 7 | TAO/USD | 186.4606 | 53.37 | +0.23% | 0.83x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 8 | NIGHT/USD | 0.03889 | 51.37 | -0.38% | 1.51x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 9 | SOL/USD | 60.33 | 50.01 | -0.25% | 0.23x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | USELESS/USD | 0.12522 | 45.47 | -0.31% | 7.10x | MODERATE 48/100 | VERY_HIGH 72/100 | Watch |
| 11 | CC/USD | 0.0909 | 35.25 | +0.02% | 1.00x | WEAK 43/100 | HIGH 67/100 | Watch |
| 12 | AAVE/USD | 95.57 | 31.68 | +0.13% | 0.56x | WEAK 36/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 42.65 | 63.44 | +0.14% | 4.21x | 9078 | STRONG 87/100 | HIGH 55/100 | Watch |
| 2 | CAP/USD | 0.108908 | 52.69 | +0.05% | 11.73x | 4699 | STRONG 71/100 | HIGH 60/100 | Watch |

**Same-run overlap:** LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
