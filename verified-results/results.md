# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T16:10:42.573411+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47539861892
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** f6369922e2f4d73cc2bc17c8cee145315b8a33e1 (atomic ledger/results publication)
**Ledger generation:** 3142 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 22.541 | 91.207 | 81.081 | +4.26% | +0.95% | 1.54x | 7.5 | 2026-12-05T16:10:37.899586+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TON/USD | 0.721 | 83.775 | 68.775 | +4.95% | +0.00% | 3.31x | 13.9 | 2026-12-05T16:10:37.899586+00:00 | Not calibrated | STRONG 82/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ASTER/USD | 0.37117 | 81.276 | 79.602 | +9.02% | +0.82% | 0.76x | 12.1 | 2026-12-05T16:10:37.899586+00:00 | Not calibrated | MODERATE 66/100 | HIGH 68/100 | Watch | WATCH |
| 4 | CT/USD | 0.1347 | 70.820 | 65.620 | +8.54% | +0.45% | 1.30x | 22.3 | 2026-12-05T16:10:37.899586+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | XLM/USD | 0.1052 | 56.855 | 61.225 | +1.41% | -0.09% | 0.61x | 7.2 | 2026-12-05T16:10:37.899586+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | MEGA/USD | 0.0352 | 52.190 | 41.394 | +2.65% | -0.26% | 2.21x | 17.0 | 2026-12-05T16:10:37.899586+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | AUD/USD | 0.65788 | 48.496 | 55.500 | +0.26% | +0.01% | 0.29x | 2.6 | 2026-12-05T16:10:37.899586+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | HBAR/USD | 0.04419 | 46.989 | 55.441 | +0.39% | -0.45% | 0.38x | 4.5 | 2026-12-05T16:10:37.899586+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | SKY/USD | 0.04072 | 45.465 | 42.113 | +1.80% | +0.39% | 1.14x | 12.2 | 2026-12-05T16:10:37.899586+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | USELESS/USD | 0.07012 | 44.002 | 41.233 | +2.45% | -0.54% | 1.55x | 31.4 | 2026-12-05T16:10:37.899586+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 81.081 | 22.541 | +0.95% | 1.54x |
| 2 | ASTER/USD | 79.602 | 0.37117 | +0.82% | 0.76x |
| 3 | TON/USD | 68.775 | 0.721 | +0.00% | 3.31x |
| 4 | CT/USD | 65.620 | 0.1347 | +0.45% | 1.30x |
| 5 | XLM/USD | 61.225 | 0.1052 | -0.09% | 0.61x |
| 6 | AUD/USD | 55.500 | 0.65788 | +0.01% | 0.29x |
| 7 | HBAR/USD | 55.441 | 0.04419 | -0.45% | 0.38x |
| 8 | SKY/USD | 42.113 | 0.04072 | +0.39% | 1.14x |
| 9 | MEGA/USD | 41.394 | 0.0352 | -0.26% | 2.21x |
| 10 | USELESS/USD | 41.233 | 0.07012 | -0.54% | 1.55x |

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

- Persisted scans: 3142; predictions: 28672; observations: 1905540.
- Matured sampled outcomes across 1/6/24/48h: 79476; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 421 (sampled only; not a success-rate estimate).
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

**Writer:** 47539861892 · **Generation:** 3142 · **Legacy run:** 47539861892
**Main quote time:** 2026-12-05T16:10:42.573411+00:00 · **Legacy report time:** 2026-12-05T16:11:18.094435+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 22.541 | 91.21 | +0.95% | 1.54x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TON/USD | 0.721 | 83.78 | +0.00% | 3.31x | STRONG 82/100 | HIGH 61/100 | Watch |
| 3 | ASTER/USD | 0.37117 | 81.28 | +0.82% | 0.76x | MODERATE 66/100 | HIGH 68/100 | Watch |
| 4 | CT/USD ⭐ | 0.1347 | 70.82 | +0.45% | 1.30x | STRONG 70/100 | VERY_HIGH 72/100 | Watch |
| 5 | XLM/USD | 0.1052 | 56.85 | -0.09% | 0.61x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | MEGA/USD | 0.0352 | 52.19 | -0.26% | 2.21x | MODERATE 51/100 | VERY_HIGH 79/100 | Watch |
| 7 | AUD/USD | 0.65788 | 48.50 | +0.01% | 0.29x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 8 | HBAR/USD | 0.04419 | 46.99 | -0.45% | 0.38x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | SKY/USD ⭐ | 0.04072 | 45.47 | +0.39% | 1.14x | MODERATE 63/100 | VERY_HIGH 73/100 | Watch |
| 10 | USELESS/USD | 0.07012 | 44.00 | -0.54% | 1.55x | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.12006 | 93.13 | +2.41% | 1.23x | 39982 | STRONG 77/100 | HIGH 68/100 | Watch |
| 2 | VVV/USD ⭐ | 22.558 | 90.00 | +0.95% | 1.54x | 18268 | STRONG 90/100 | HIGH 67/100 | Consider small entry |
| 3 | CT/USD ⭐ | 0.1347 | 73.25 | +0.45% | 1.30x | 2600 | STRONG 72/100 | VERY_HIGH 72/100 | Watch |
| 4 | SKY/USD ⭐ | 0.04072 | 48.72 | +0.39% | 1.14x | 7037 | MODERATE 64/100 | VERY_HIGH 73/100 | Watch |
| 5 | DGAI/USD | 0.8152 | 48.23 | +0.10% | 1.03x | 41704 | WEAK 39/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** VVV/USD, CT/USD, SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
