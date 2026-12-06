# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T18:36:39.832764+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47686109171
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 54f5fecdca7c62445a03b26365af9d0b99e55b35 (atomic ledger/results publication)
**Ledger generation:** 3281 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 155.5303 | 111.153 | 96.735 | +7.91% | -0.12% | 5.40x | 6.5 | 2026-12-06T18:36:32.358587+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SOL/USD | 61.58 | 109.692 | 99.188 | +8.89% | -0.24% | 2.17x | 1.6 | 2026-12-06T18:36:32.358587+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | HYPE/USD | 62.18 | 108.628 | 94.510 | +5.87% | +0.55% | 2.14x | 3.2 | 2026-12-06T18:36:32.358587+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ETH/USD | 1441.8 | 107.336 | 99.965 | +8.58% | +0.11% | 1.68x | 0.1 | 2026-12-06T18:36:32.358587+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 5 | LTC/USD | 34.03 | 107.101 | 92.395 | +5.55% | -0.06% | 3.41x | 2.9 | 2026-12-06T18:36:32.358587+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SUI/USD | 0.5915 | 105.352 | 91.366 | +5.44% | -0.20% | 4.57x | 3.4 | 2026-12-06T18:36:32.358587+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XBT/USD | 46087.1 | 105.033 | 99.989 | +7.11% | -0.14% | 1.57x | 0.0 | 2026-12-06T18:36:32.358587+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 8 | BNB/USD | 457.47 | 102.176 | 86.486 | +7.70% | +0.14% | 3.37x | 3.1 | 2026-12-06T18:36:32.358587+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ADA/USD | 0.129136 | 101.846 | 92.887 | +5.80% | +0.03% | 1.88x | 5.4 | 2026-12-06T18:36:32.358587+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0490393 | 100.103 | 99.816 | +10.22% | -0.26% | 1.16x | 0.4 | 2026-12-06T18:36:32.358587+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 11 | UNI/USD | 4.0111 | 96.238 | 93.553 | +7.11% | +0.06% | 1.24x | 4.7 | 2026-12-06T18:36:32.358587+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XRP/USD | 0.77173 | 94.010 | 87.389 | +4.70% | -0.04% | 1.68x | 1.0 | 2026-12-06T18:36:32.358587+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.989 | 46087.1 | -0.14% | 1.57x |
| 2 | ETH/USD | 99.965 | 1441.8 | +0.11% | 1.68x |
| 3 | XDG/USD | 99.816 | 0.0490393 | -0.26% | 1.16x |
| 4 | SOL/USD | 99.188 | 61.58 | -0.24% | 2.17x |
| 5 | TAO/USD | 96.735 | 155.5303 | -0.12% | 5.40x |
| 6 | HYPE/USD | 94.510 | 62.18 | +0.55% | 2.14x |
| 7 | UNI/USD | 93.553 | 4.0111 | +0.06% | 1.24x |
| 8 | ADA/USD | 92.887 | 0.129136 | +0.03% | 1.88x |
| 9 | LTC/USD | 92.395 | 34.03 | -0.06% | 3.41x |
| 10 | SUI/USD | 91.366 | 0.5915 | -0.20% | 4.57x |
| 11 | XRP/USD | 87.389 | 0.77173 | -0.04% | 1.68x |
| 12 | BNB/USD | 86.486 | 457.47 | +0.14% | 3.37x |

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

- Persisted scans: 3281; predictions: 30333; observations: 1989915.
- Matured sampled outcomes across 1/6/24/48h: 85279; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 572 (sampled only; not a success-rate estimate).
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

**Writer:** 47686109171 · **Generation:** 3281 · **Legacy run:** 47686109171
**Main quote time:** 2026-12-06T18:36:39.832764+00:00 · **Legacy report time:** 2026-12-06T18:37:04.402005+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 155.5303 | 111.15 | -0.12% | 5.40x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | SOL/USD | 61.58 | 109.69 | -0.24% | 2.17x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | HYPE/USD ⭐ | 62.18 | 108.63 | +0.55% | 2.14x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1441.8 | 107.34 | +0.11% | 1.68x | STRONG 95/100 | HIGH 55/100 | Watch |
| 5 | LTC/USD | 34.03 | 107.10 | -0.06% | 3.41x | STRONG 80/100 | HIGH 61/100 | Watch |
| 6 | SUI/USD | 0.5915 | 105.35 | -0.20% | 4.57x | STRONG 80/100 | HIGH 61/100 | Watch |
| 7 | XBT/USD | 46087.1 | 105.03 | -0.14% | 1.57x | STRONG 70/100 | HIGH 61/100 | Watch |
| 8 | BNB/USD ⭐ | 457.47 | 102.18 | +0.14% | 3.37x | STRONG 100/100 | HIGH 55/100 | Watch |
| 9 | ADA/USD | 0.129136 | 101.85 | +0.03% | 1.88x | STRONG 85/100 | HIGH 55/100 | Watch |
| 10 | XDG/USD | 0.0490393 | 100.10 | -0.26% | 1.16x | MODERATE 60/100 | HIGH 68/100 | Watch |
| 11 | UNI/USD ⭐ | 4.0111 | 96.24 | +0.06% | 1.24x | STRONG 83/100 | HIGH 62/100 | Watch |
| 12 | XRP/USD | 0.77173 | 94.01 | -0.04% | 1.68x | MODERATE 67/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1441.96 | 100.00 | +0.11% | 1.68x | 63468 | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | HYPE/USD ⭐ | 62.1 | 99.76 | +0.55% | 2.14x | 28267 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | BNB/USD ⭐ | 457.51 | 92.47 | +0.14% | 3.37x | 7858 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | UNI/USD ⭐ | 4.0123 | 88.72 | +0.06% | 1.24x | 11825 | STRONG 79/100 | HIGH 62/100 | Watch |

**Same-run overlap:** HYPE/USD, ETH/USD, BNB/USD, UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
