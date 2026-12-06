# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T10:56:59.429987+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47640938804
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 923153a45addc4ca262956cff615ef6188a5209a (atomic ledger/results publication)
**Ledger generation:** 3234 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | INJ/USD | 5.362 | 110.273 | 95.338 | +9.90% | +2.98% | 1.00x | 9.3 | 2026-12-06T10:56:51.117781+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 2 | HYPE/USD | 62.41 | 103.758 | 98.061 | +6.27% | +0.73% | 1.21x | 1.6 | 2026-12-06T10:56:51.117781+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 3 | UNI/USD | 3.9331 | 103.750 | 90.071 | +5.03% | +0.38% | 2.18x | 0.3 | 2026-12-06T10:56:51.117781+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | TAO/USD | 152.9717 | 101.732 | 93.835 | +6.14% | +0.41% | 1.58x | 8.2 | 2026-12-06T10:56:51.117781+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ARB/USD | 0.1093 | 100.131 | 88.973 | +7.90% | +0.92% | 1.66x | 9.1 | 2026-12-06T10:56:51.117781+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | BCH/USD | 173.24 | 98.903 | 89.706 | +9.74% | -0.86% | 2.35x | 5.2 | 2026-12-06T10:56:51.117781+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ETH/USD | 1413.59 | 96.508 | 98.974 | +6.45% | +0.10% | 0.70x | 2.1 | 2026-12-06T10:56:51.117781+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SOL/USD | 60.02 | 93.618 | 97.120 | +6.14% | -0.03% | 0.67x | 1.7 | 2026-12-06T10:56:51.117781+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | AAVE/USD | 82.22 | 89.528 | 86.546 | +7.80% | +0.97% | 0.81x | 6.1 | 2026-12-06T10:56:51.117781+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0467705 | 88.814 | 90.857 | +5.12% | +0.46% | 0.56x | 0.0 | 2026-12-06T10:56:51.117781+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.198e-06 | 84.365 | 88.912 | +6.39% | -0.65% | 0.87x | 12.5 | 2026-12-06T10:56:51.117781+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 12 | XBT/USD | 44928 | 82.087 | 85.902 | +4.42% | +0.22% | 0.51x | 0.0 | 2026-12-06T10:56:51.117781+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 98.974 | 1413.59 | +0.10% | 0.70x |
| 2 | HYPE/USD | 98.061 | 62.41 | +0.73% | 1.21x |
| 3 | SOL/USD | 97.120 | 60.02 | -0.03% | 0.67x |
| 4 | INJ/USD | 95.338 | 5.362 | +2.98% | 1.00x |
| 5 | TAO/USD | 93.835 | 152.9717 | +0.41% | 1.58x |
| 6 | XDG/USD | 90.857 | 0.0467705 | +0.46% | 0.56x |
| 7 | UNI/USD | 90.071 | 3.9331 | +0.38% | 2.18x |
| 8 | BCH/USD | 89.706 | 173.24 | -0.86% | 2.35x |
| 9 | ARB/USD | 88.973 | 0.1093 | +0.92% | 1.66x |
| 10 | PEPE/USD | 88.912 | 3.198e-06 | -0.65% | 0.87x |
| 11 | AAVE/USD | 86.546 | 82.22 | +0.97% | 0.81x |
| 12 | XBT/USD | 85.902 | 44928 | +0.22% | 0.51x |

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

- Persisted scans: 3234; predictions: 29769; observations: 1961384.
- Matured sampled outcomes across 1/6/24/48h: 83471; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 518 (sampled only; not a success-rate estimate).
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

**Writer:** 47640938804 · **Generation:** 3234 · **Legacy run:** 47640938804
**Main quote time:** 2026-12-06T10:56:59.429987+00:00 · **Legacy report time:** 2026-12-06T10:57:35.546352+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 5.362 | 110.27 | +2.98% | 1.00x | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | HYPE/USD ⭐ | 62.41 | 103.76 | +0.73% | 1.21x | STRONG 95/100 | HIGH 62/100 | Watch |
| 3 | UNI/USD ⭐ | 3.9331 | 103.75 | +0.38% | 2.18x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | TAO/USD ⭐ | 152.9717 | 101.73 | +0.41% | 1.58x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ARB/USD ⭐ | 0.1093 | 100.13 | +0.92% | 1.66x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | BCH/USD | 173.24 | 98.90 | -0.86% | 2.35x | STRONG 79/100 | HIGH 61/100 | Watch |
| 7 | ETH/USD | 1413.59 | 96.51 | +0.10% | 0.70x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 8 | SOL/USD | 60.02 | 93.62 | -0.03% | 0.67x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 9 | AAVE/USD | 82.22 | 89.53 | +0.97% | 0.81x | STRONG 75/100 | HIGH 62/100 | Watch |
| 10 | XDG/USD | 0.0467705 | 88.81 | +0.46% | 0.56x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 11 | PEPE/USD | 3.198e-06 | 84.36 | -0.65% | 0.87x | WEAK 42/100 | VERY_HIGH 74/100 | Watch |
| 12 | XBT/USD | 44928 | 82.09 | +0.22% | 0.51x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 5.36 | 96.82 | +2.98% | 1.00x | 23073 | STRONG 93/100 | HIGH 62/100 | Watch |
| 2 | NEAR/USD | 2.93 | 96.78 | +1.26% | 3.97x | 36707 | STRONG 98/100 | HIGH 61/100 | Consider small entry |
| 3 | UNI/USD ⭐ | 3.9319 | 96.68 | +0.38% | 2.18x | 20007 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | HYPE/USD ⭐ | 62.42 | 96.59 | +0.73% | 1.21x | 45531 | STRONG 93/100 | HIGH 62/100 | Watch |
| 5 | NIGHT/USD | 0.04489 | 95.76 | +0.88% | 11.00x | 35687 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | TAO/USD ⭐ | 152.7293 | 88.57 | +0.41% | 1.58x | 17597 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 7 | ARB/USD ⭐ | 0.1096 | 86.54 | +0.92% | 1.66x | 5455 | STRONG 98/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** INJ/USD, HYPE/USD, UNI/USD, TAO/USD, ARB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
