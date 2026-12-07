# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T01:22:44.018873+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47728285307
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** ec3a75a507fe73f70ee5fa20f3a718a45b9e0bae (atomic ledger/results publication)
**Ledger generation:** 3322 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | AAVE/USD | 85.58 | 63.705 | 42.751 | +0.41% | +1.19% | 7.73x | 5.8 | 2026-12-07T01:22:38.845020+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XMR/USD | 300.06 | 63.303 | 53.952 | +0.61% | +1.28% | 1.30x | 10.7 | 2026-12-07T01:22:38.845020+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 3 | LTC/USD | 35.08 | 60.114 | 60.221 | +1.15% | +0.34% | 0.82x | 5.7 | 2026-12-07T01:22:38.845020+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.536e-06 | 58.861 | 57.555 | +0.77% | +1.08% | 0.59x | 5.7 | 2026-12-07T01:22:38.845020+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | HBAR/USD | 0.05007 | 55.259 | 54.665 | +0.38% | +0.99% | 0.56x | 6.0 | 2026-12-07T01:22:38.845020+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | FIL/USD | 0.4171 | 48.207 | 31.574 | +0.63% | +1.14% | 2.09x | 9.6 | 2026-12-07T01:22:38.845020+00:00 | Not calibrated | STRONG 79/100 | HIGH 60/100 | Watch | WATCH |
| 7 | XPL/USD | 0.02367 | 45.522 | 39.765 | +1.07% | +2.09% | 0.53x | 4.2 | 2026-12-07T01:22:38.845020+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | ICNT/USD | 0.2818 | 43.756 | 32.255 | +2.36% | +1.77% | 1.26x | 35.7 | 2026-12-07T01:22:38.845020+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 9 | AERO/USD | 0.3272 | 42.978 | 34.851 | +0.52% | +0.12% | 1.75x | 6.1 | 2026-12-07T01:22:38.845020+00:00 | Not calibrated | MODERATE 56/100 | HIGH 60/100 | Watch | WATCH |
| 10 | CAP/USD | 0.086198 | 39.743 | 37.821 | +1.42% | +0.49% | 0.95x | 6.2 | 2026-12-07T01:22:38.845020+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 60.221 | 35.08 | +0.34% | 0.82x |
| 2 | PEPE/USD | 57.555 | 3.536e-06 | +1.08% | 0.59x |
| 3 | HBAR/USD | 54.665 | 0.05007 | +0.99% | 0.56x |
| 4 | XMR/USD | 53.952 | 300.06 | +1.28% | 1.30x |
| 5 | AAVE/USD | 42.751 | 85.58 | +1.19% | 7.73x |
| 6 | XPL/USD | 39.765 | 0.02367 | +2.09% | 0.53x |
| 7 | CAP/USD | 37.821 | 0.086198 | +0.49% | 0.95x |
| 8 | AERO/USD | 34.851 | 0.3272 | +0.12% | 1.75x |
| 9 | ICNT/USD | 32.255 | 0.2818 | +1.77% | 1.26x |
| 10 | FIL/USD | 31.574 | 0.4171 | +1.14% | 2.09x |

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

- Persisted scans: 3322; predictions: 30800; observations: 2014840.
- Matured sampled outcomes across 1/6/24/48h: 86869; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 595 (sampled only; not a success-rate estimate).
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

**Writer:** 47728285307 · **Generation:** 3322 · **Legacy run:** 47728285307
**Main quote time:** 2026-12-07T01:22:44.018873+00:00 · **Legacy report time:** 2026-12-07T01:23:23.301224+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | AAVE/USD ⭐ | 85.58 | 63.70 | +1.19% | 7.73x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 2 | XMR/USD ⭐ | 300.06 | 63.30 | +1.28% | 1.30x | STRONG 72/100 | HIGH 61/100 | Watch |
| 3 | LTC/USD | 35.08 | 60.11 | +0.34% | 0.82x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 4 | PEPE/USD | 3.536e-06 | 58.86 | +1.08% | 0.59x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 5 | HBAR/USD | 0.05007 | 55.26 | +0.99% | 0.56x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 6 | FIL/USD ⭐ | 0.4171 | 48.21 | +1.14% | 2.09x | STRONG 89/100 | HIGH 60/100 | Consider small entry |
| 7 | XPL/USD | 0.02367 | 45.52 | +2.09% | 0.53x | MODERATE 53/100 | VERY_HIGH 75/100 | Watch |
| 8 | ICNT/USD ⭐ | 0.2818 | 43.76 | +1.77% | 1.26x | MODERATE 52/100 | VERY_HIGH 72/100 | Watch |
| 9 | AERO/USD ⭐ | 0.3272 | 42.98 | +0.12% | 1.75x | MODERATE 66/100 | HIGH 60/100 | Watch |
| 10 | CAP/USD | 0.086198 | 39.74 | +0.49% | 0.95x | MODERATE 50/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ICNT/USD ⭐ | 0.2818 | 58.86 | +1.77% | 1.26x | 5733 | MODERATE 59/100 | VERY_HIGH 82/100 | Watch |
| 2 | XMR/USD ⭐ | 299.61 | 49.88 | +1.28% | 1.30x | 13438 | STRONG 70/100 | HIGH 55/100 | Watch |
| 3 | AVAX/USD | 5.668 | 49.67 | +0.71% | 2.98x | 4941 | STRONG 80/100 | HIGH 55/100 | Watch |
| 4 | AAVE/USD ⭐ | 85.58 | 47.14 | +1.19% | 7.73x | 6065 | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 5 | PUMP/USD | 0.002372 | 40.77 | +0.89% | 9.31x | 3955 | STRONG 75/100 | HIGH 55/100 | Watch |
| 6 | AERO/USD ⭐ | 0.3277 | 38.83 | +0.12% | 1.75x | 2935 | MODERATE 64/100 | HIGH 60/100 | Watch |
| 7 | FIL/USD ⭐ | 0.417 | 37.32 | +1.14% | 2.09x | 2532 | STRONG 84/100 | HIGH 60/100 | Consider small entry |
| 8 | DCR/USD | 9.41 | 37.26 | +0.21% | 6.60x | 3087 | STRONG 74/100 | HIGH 67/100 | Watch |

**Same-run overlap:** AAVE/USD, XMR/USD, FIL/USD, ICNT/USD, AERO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
