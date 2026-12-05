# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T01:35:06.842386+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47461668953
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** c6db8c51dd3a315594e02d81c0de21d7cd1249d7 (atomic ledger/results publication)
**Ledger generation:** 3066 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 605; OHLC screened: 8.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.03458 | 84.885 | 94.189 | +7.76% | -0.97% | 0.56x | 11.6 | 2026-12-05T01:35:04.296614+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | PAXG/USD | 3759.45 | 53.590 | 56.268 | +0.27% | -0.12% | 0.79x | 1.3 | 2026-12-05T01:35:04.296614+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 3 | XAUT/USD | 3756.7 | 45.843 | 46.258 | +0.25% | -0.08% | 1.00x | 0.3 | 2026-12-05T01:35:04.296614+00:00 | Not calibrated | WEAK 28/100 | HIGH 68/100 | Do nothing | WATCH |
| 4 | SKY/USD | 0.04084 | 40.988 | 38.993 | +2.10% | -0.80% | 1.60x | 19.7 | 2026-12-05T01:35:04.296614+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | BIGTIME/USD | 0.004539 | 39.801 | 34.822 | +2.44% | +1.52% | 0.74x | 28.7 | 2026-12-05T01:35:04.296614+00:00 | Not calibrated | WEAK 40/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | ASTER/USD | 0.34508 | 38.291 | 39.198 | +1.36% | -0.33% | 1.07x | 16.2 | 2026-12-05T01:35:04.296614+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 74/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 94.189 | 0.03458 | -0.97% | 0.56x |
| 2 | PAXG/USD | 56.268 | 3759.45 | -0.12% | 0.79x |
| 3 | XAUT/USD | 46.258 | 3756.7 | -0.08% | 1.00x |
| 4 | ASTER/USD | 39.198 | 0.34508 | -0.33% | 1.07x |
| 5 | SKY/USD | 38.993 | 0.04084 | -0.80% | 1.60x |
| 6 | BIGTIME/USD | 34.822 | 0.004539 | +1.52% | 0.74x |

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

- Persisted scans: 3066; predictions: 27827; observations: 1859466.
- Matured sampled outcomes across 1/6/24/48h: 77028; gap abstentions: 30737. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47461668953 · **Generation:** 3066 · **Legacy run:** 47461668953
**Main quote time:** 2026-12-05T01:35:06.842386+00:00 · **Legacy report time:** 2026-12-05T01:35:33.454797+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.03458 | 84.89 | -0.97% | 0.56x | WEAK 42/100 | VERY_HIGH 82/100 | Watch |
| 2 | PAXG/USD | 3759.45 | 53.59 | -0.12% | 0.79x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 3 | XAUT/USD | 3756.7 | 45.84 | -0.08% | 1.00x | WEAK 28/100 | HIGH 68/100 | Do nothing |
| 4 | SKY/USD | 0.04084 | 40.99 | -0.80% | 1.60x | WEAK 35/100 | VERY_HIGH 72/100 | Watch |
| 5 | BIGTIME/USD | 0.004539 | 39.80 | +1.52% | 0.74x | WEAK 40/100 | EXTREME 87/100 | Do nothing |
| 6 | ASTER/USD | 0.34508 | 38.29 | -0.33% | 1.07x | WEAK 24/100 | VERY_HIGH 74/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
