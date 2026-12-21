# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T04:57:03.846541+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50730772336
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 064ebcd2db76f5e53af76ce0d868b2d6e18369f4 (atomic ledger/results publication)
**Ledger generation:** 4847 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 67.42 | 70.736 | 56.550 | +0.33% | -0.16% | 3.12x | 1.5 | 2026-12-21T04:56:57.250940+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 2 | STRK/USD | 0.05553 | 59.423 | 68.721 | +3.14% | -1.01% | 0.58x | 12.6 | 2026-12-21T04:56:57.250940+00:00 | Not calibrated | WEAK 30/100 | EXTREME 86/100 | Do nothing | WATCH |
| 3 | ENA/USD | 0.1258 | 56.130 | 41.130 | +0.56% | +0.00% | 5.85x | 15.9 | 2026-12-21T04:56:57.250940+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SKY/USD | 0.04496 | 47.907 | 32.684 | +0.85% | +0.04% | 5.43x | 8.9 | 2026-12-21T04:56:57.250940+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 5 | DCR/USD | 7.503 | 34.910 | 35.023 | +0.81% | -0.13% | 1.06x | 2.7 | 2026-12-21T04:56:57.250940+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 6 | PONS/USD | 0.1548 | 31.844 | 32.654 | +1.04% | -0.58% | 1.21x | 13.0 | 2026-12-21T04:56:57.250940+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 68.721 | 0.05553 | -1.01% | 0.58x |
| 2 | HYPE/USD | 56.550 | 67.42 | -0.16% | 3.12x |
| 3 | ENA/USD | 41.130 | 0.1258 | +0.00% | 5.85x |
| 4 | DCR/USD | 35.023 | 7.503 | -0.13% | 1.06x |
| 5 | SKY/USD | 32.684 | 0.04496 | +0.04% | 5.43x |
| 6 | PONS/USD | 32.654 | 0.1548 | -0.58% | 1.21x |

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

- Persisted scans: 4847; predictions: 47592; observations: 2928709.
- Matured sampled outcomes across 1/6/24/48h: 140622; gap abstentions: 46696. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50730772336 · **Generation:** 4847 · **Legacy run:** 50730772336
**Main quote time:** 2026-12-21T04:57:03.846541+00:00 · **Legacy report time:** 2026-12-21T04:57:34.277753+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 67.42 | 70.74 | -0.16% | 3.12x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 2 | STRK/USD | 0.05553 | 59.42 | -1.01% | 0.58x | WEAK 30/100 | EXTREME 86/100 | Do nothing |
| 3 | ENA/USD | 0.1258 | 56.13 | +0.00% | 5.85x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | SKY/USD | 0.04496 | 47.91 | +0.04% | 5.43x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 5 | DCR/USD | 7.503 | 34.91 | -0.13% | 1.06x | WEAK 27/100 | VERY_HIGH 80/100 | Do nothing |
| 6 | PONS/USD | 0.1548 | 31.84 | -0.58% | 1.21x | WEAK 21/100 | VERY_HIGH 79/100 | Do nothing |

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
