# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T10:16:51.607865+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47637386469
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 92251763617bcffd74eee155d06b68aaf68f0bc5 (atomic ledger/results publication)
**Ledger generation:** 3230 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1409.82 | 102.922 | 98.154 | +6.17% | +0.20% | 1.38x | 0.1 | 2026-12-06T10:16:45.533122+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | BCH/USD | 170.08 | 102.918 | 87.800 | +7.74% | +0.02% | 3.21x | 8.2 | 2026-12-06T10:16:45.533122+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0464354 | 100.361 | 85.380 | +4.37% | -0.00% | 2.55x | 0.4 | 2026-12-06T10:16:45.533122+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XBT/USD | 44759.2 | 99.905 | 83.156 | +4.02% | +0.35% | 4.25x | 0.0 | 2026-12-06T10:16:45.533122+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | SOL/USD | 59.53 | 97.715 | 91.048 | +5.27% | +0.25% | 1.54x | 1.7 | 2026-12-06T10:16:45.533122+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | UNI/USD | 3.894 | 94.715 | 78.775 | +3.98% | +0.19% | 5.31x | 8.2 | 2026-12-06T10:16:45.533122+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 7 | HYPE/USD | 61.71 | 93.552 | 89.708 | +5.07% | +0.29% | 1.24x | 1.6 | 2026-12-06T10:16:45.533122+00:00 | Not calibrated | STRONG 82/100 | HIGH 62/100 | Watch | WATCH |
| 8 | TAO/USD | 151.2058 | 90.239 | 88.474 | +4.91% | +0.07% | 1.14x | 1.8 | 2026-12-06T10:16:45.533122+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 9 | STRK/USD | 0.0675 | 90.177 | 79.484 | +6.25% | +1.74% | 1.20x | 38.5 | 2026-12-06T10:16:45.533122+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.184e-06 | 87.895 | 88.053 | +5.92% | +0.44% | 0.76x | 9.4 | 2026-12-06T10:16:45.533122+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 11 | BNB/USD | 443.08 | 83.273 | 78.685 | +4.32% | -0.03% | 1.48x | 2.3 | 2026-12-06T10:16:45.533122+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 12 | INJ/USD | 5.157 | 79.198 | 91.003 | +5.70% | -0.96% | 0.30x | 7.8 | 2026-12-06T10:16:45.533122+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 98.154 | 1409.82 | +0.20% | 1.38x |
| 2 | SOL/USD | 91.048 | 59.53 | +0.25% | 1.54x |
| 3 | INJ/USD | 91.003 | 5.157 | -0.96% | 0.30x |
| 4 | HYPE/USD | 89.708 | 61.71 | +0.29% | 1.24x |
| 5 | TAO/USD | 88.474 | 151.2058 | +0.07% | 1.14x |
| 6 | PEPE/USD | 88.053 | 3.184e-06 | +0.44% | 0.76x |
| 7 | BCH/USD | 87.800 | 170.08 | +0.02% | 3.21x |
| 8 | XDG/USD | 85.380 | 0.0464354 | -0.00% | 2.55x |
| 9 | XBT/USD | 83.156 | 44759.2 | +0.35% | 4.25x |
| 10 | STRK/USD | 79.484 | 0.0675 | +1.74% | 1.20x |
| 11 | UNI/USD | 78.775 | 3.894 | +0.19% | 5.31x |
| 12 | BNB/USD | 78.685 | 443.08 | -0.03% | 1.48x |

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

- Persisted scans: 3230; predictions: 29721; observations: 1958956.
- Matured sampled outcomes across 1/6/24/48h: 83312; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 513 (sampled only; not a success-rate estimate).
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

**Writer:** 47637386469 · **Generation:** 3230 · **Legacy run:** 47637386469
**Main quote time:** 2026-12-06T10:16:51.607865+00:00 · **Legacy report time:** 2026-12-06T10:17:26.289270+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1409.82 | 102.92 | +0.20% | 1.38x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | BCH/USD | 170.08 | 102.92 | +0.02% | 3.21x | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | XDG/USD | 0.0464354 | 100.36 | -0.00% | 2.55x | STRONG 80/100 | HIGH 61/100 | Watch |
| 4 | XBT/USD ⭐ | 44759.2 | 99.90 | +0.35% | 4.25x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SOL/USD ⭐ | 59.53 | 97.71 | +0.25% | 1.54x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | UNI/USD ⭐ | 3.894 | 94.71 | +0.19% | 5.31x | STRONG 100/100 | HIGH 55/100 | Watch |
| 7 | HYPE/USD ⭐ | 61.71 | 93.55 | +0.29% | 1.24x | STRONG 92/100 | HIGH 62/100 | Watch |
| 8 | TAO/USD ⭐ | 151.2058 | 90.24 | +0.07% | 1.14x | STRONG 80/100 | HIGH 62/100 | Watch |
| 9 | STRK/USD ⭐ | 0.0675 | 90.18 | +1.74% | 1.20x | STRONG 75/100 | VERY_HIGH 74/100 | Watch |
| 10 | PEPE/USD | 3.184e-06 | 87.89 | +0.44% | 0.76x | STRONG 74/100 | HIGH 62/100 | Watch |
| 11 | BNB/USD | 443.08 | 83.27 | -0.03% | 1.48x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 12 | INJ/USD | 5.157 | 79.20 | -0.96% | 0.30x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 44863.9 | 100.00 | +0.35% | 4.25x | 292392 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 59.63 | 99.56 | +0.25% | 1.54x | 75503 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | UNI/USD ⭐ | 3.896 | 98.30 | +0.19% | 5.31x | 21003 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD ⭐ | 1411.61 | 97.29 | +0.20% | 1.38x | 95908 | STRONG 94/100 | HIGH 55/100 | Watch |
| 5 | HYPE/USD ⭐ | 61.73 | 95.35 | +0.29% | 1.24x | 48358 | STRONG 93/100 | HIGH 62/100 | Watch |
| 6 | AAVE/USD | 79.94 | 92.12 | +0.11% | 3.74x | 9285 | STRONG 91/100 | HIGH 55/100 | Watch |
| 7 | STRK/USD ⭐ | 0.06917 | 91.02 | +1.74% | 1.20x | 30471 | STRONG 76/100 | VERY_HIGH 74/100 | Watch |
| 8 | TAO/USD ⭐ | 151.2832 | 85.78 | +0.07% | 1.14x | 18630 | STRONG 78/100 | HIGH 62/100 | Watch |
| 9 | PEAQ/USD | 0.01981 | 82.09 | +0.96% | 1.94x | 4612 | STRONG 86/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** ETH/USD, XBT/USD, SOL/USD, UNI/USD, HYPE/USD, TAO/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
