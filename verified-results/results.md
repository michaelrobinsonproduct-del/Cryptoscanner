# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T17:58:21.315246+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49608256878
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2fa236c7dc44a2e23709a9250c6a47568b366128 (atomic ledger/results publication)
**Ledger generation:** 4276 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09887 | 94.001 | 93.927 | +8.65% | -0.36% | 1.19x | 12.1 | 2026-12-15T17:58:14.035334+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | HYPE/USD | 62.21 | 88.733 | 69.020 | +2.12% | +0.94% | 4.64x | 1.6 | 2026-12-15T17:58:14.035334+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | STRK/USD | 0.04454 | 77.423 | 73.081 | +5.22% | +1.02% | 0.92x | 20.2 | 2026-12-15T17:58:14.035334+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | LIGHTER/USD | 2.103 | 75.143 | 61.560 | +5.68% | -0.28% | 4.62x | 19.1 | 2026-12-15T17:58:14.035334+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | CC/USD | 0.0731 | 72.961 | 68.490 | +4.50% | +0.23% | 1.33x | 4.1 | 2026-12-15T17:58:14.035334+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 6 | INJ/USD | 4.721 | 72.009 | 54.988 | +2.12% | +0.40% | 2.81x | 2.1 | 2026-12-15T17:58:14.035334+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | QNT/USD | 113.78 | 71.195 | 62.279 | +2.33% | -0.25% | 2.01x | 3.5 | 2026-12-15T17:58:14.035334+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ETH/USD | 1390.51 | 69.044 | 58.480 | +0.50% | +0.16% | 1.98x | 0.1 | 2026-12-15T17:58:14.035334+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 9 | TRUMP/USD | 0.7497 | 57.901 | 47.976 | +2.77% | +0.69% | 1.65x | 6.7 | 2026-12-15T17:58:14.035334+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 10 | XAUT/USD | 3699.7 | 56.550 | 45.417 | +1.45% | +0.21% | 2.01x | 0.3 | 2026-12-15T17:58:14.035334+00:00 | Not calibrated | STRONG 83/100 | HIGH 60/100 | Watch | WATCH |
| 11 | ADA/USD | 0.120495 | 55.369 | 59.723 | +2.37% | +0.15% | 0.49x | 6.8 | 2026-12-15T17:58:14.035334+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | PENGU/USD | 0.003003 | 50.487 | 34.319 | +0.67% | +0.23% | 3.31x | 6.7 | 2026-12-15T17:58:14.035334+00:00 | Not calibrated | STRONG 80/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 93.927 | 0.09887 | -0.36% | 1.19x |
| 2 | STRK/USD | 73.081 | 0.04454 | +1.02% | 0.92x |
| 3 | HYPE/USD | 69.020 | 62.21 | +0.94% | 4.64x |
| 4 | CC/USD | 68.490 | 0.0731 | +0.23% | 1.33x |
| 5 | QNT/USD | 62.279 | 113.78 | -0.25% | 2.01x |
| 6 | LIGHTER/USD | 61.560 | 2.103 | -0.28% | 4.62x |
| 7 | ADA/USD | 59.723 | 0.120495 | +0.15% | 0.49x |
| 8 | ETH/USD | 58.480 | 1390.51 | +0.16% | 1.98x |
| 9 | INJ/USD | 54.988 | 4.721 | +0.40% | 2.81x |
| 10 | TRUMP/USD | 47.976 | 0.7497 | +0.69% | 1.65x |
| 11 | XAUT/USD | 45.417 | 3699.7 | +0.21% | 2.01x |
| 12 | PENGU/USD | 34.319 | 0.003003 | +0.23% | 3.31x |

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

- Persisted scans: 4276; predictions: 41224; observations: 2585965.
- Matured sampled outcomes across 1/6/24/48h: 122093; gap abstentions: 38051. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49608256878 · **Generation:** 4276 · **Legacy run:** 49608256878
**Main quote time:** 2026-12-15T17:58:21.315246+00:00 · **Legacy report time:** 2026-12-15T17:58:42.758190+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09887 | 94.00 | -0.36% | 1.19x | MODERATE 52/100 | VERY_HIGH 74/100 | Watch |
| 2 | HYPE/USD ⭐ | 62.21 | 88.73 | +0.94% | 4.64x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | STRK/USD | 0.04454 | 77.42 | +1.02% | 0.92x | MODERATE 59/100 | VERY_HIGH 74/100 | Watch |
| 4 | LIGHTER/USD | 2.103 | 75.14 | -0.28% | 4.62x | MODERATE 63/100 | VERY_HIGH 79/100 | Watch |
| 5 | CC/USD ⭐ | 0.0731 | 72.96 | +0.23% | 1.33x | STRONG 91/100 | HIGH 55/100 | Watch |
| 6 | INJ/USD | 4.721 | 72.01 | +0.40% | 2.81x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 7 | QNT/USD | 113.78 | 71.19 | -0.25% | 2.01x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 8 | ETH/USD | 1390.51 | 69.04 | +0.16% | 1.98x | STRONG 70/100 | HIGH 55/100 | Watch |
| 9 | TRUMP/USD | 0.7497 | 57.90 | +0.69% | 1.65x | STRONG 74/100 | HIGH 60/100 | Watch |
| 10 | XAUT/USD | 3699.7 | 56.55 | +0.21% | 2.01x | STRONG 83/100 | HIGH 60/100 | Watch |
| 11 | ADA/USD | 0.120495 | 55.37 | +0.15% | 0.49x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 12 | PENGU/USD | 0.003003 | 50.49 | +0.23% | 3.31x | STRONG 80/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.07313 | 84.22 | +0.23% | 1.33x | 7417 | STRONG 97/100 | HIGH 55/100 | Watch |
| 2 | HYPE/USD ⭐ | 62.23 | 82.20 | +0.94% | 4.64x | 16127 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PEARL/USD | 1.632 | 78.03 | +1.03% | 1.25x | 7547 | MODERATE 69/100 | HIGH 66/100 | Watch |

**Same-run overlap:** HYPE/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
