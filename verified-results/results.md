# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T08:06:37.083955+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49239968836
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6b584a48b2ac3ea5f980d66238b9f1914aeab967 (atomic ledger/results publication)
**Ledger generation:** 4085 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDC/USD | 0.02499 | 72.692 | 52.456 | +4.43% | +1.05% | 3.88x | 20.0 | 2026-12-14T08:06:30.905914+00:00 | Not calibrated | STRONG 81/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | MON/USD | 0.00753 | 70.360 | 69.568 | +11.39% | +0.80% | 0.68x | 26.7 | 2026-12-14T08:06:30.905914+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | ETH/USD | 1486.06 | 59.922 | 63.028 | +1.15% | +0.34% | 0.52x | 0.1 | 2026-12-14T08:06:30.905914+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | HYPE/USD | 61.78 | 59.291 | 57.139 | +0.54% | +0.42% | 1.00x | 3.2 | 2026-12-14T08:06:30.905914+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.09512 | 57.086 | 51.227 | +2.33% | +0.39% | 1.39x | 11.6 | 2026-12-14T08:06:30.905914+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SOL/USD | 57.82 | 56.324 | 58.889 | +0.68% | +0.19% | 0.65x | 1.7 | 2026-12-14T08:06:30.905914+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5807 | 55.198 | 40.961 | +0.61% | +0.19% | 2.33x | 1.7 | 2026-12-14T08:06:30.905914+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 8 | TRX/USD | 0.277584 | 52.339 | 37.024 | +0.50% | +0.06% | 2.78x | 1.4 | 2026-12-14T08:06:30.905914+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.5208 | 51.172 | 57.915 | +0.59% | +0.27% | 0.19x | 2.4 | 2026-12-14T08:06:30.905914+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | DOT/USD | 0.5614 | 39.876 | 37.252 | +0.92% | -0.46% | 1.49x | 3.6 | 2026-12-14T08:06:30.905914+00:00 | Not calibrated | WEAK 40/100 | HIGH 66/100 | Watch | WATCH |
| 11 | LINK/USD | 7.29502 | 37.228 | 45.343 | +1.21% | +0.08% | 0.15x | 2.7 | 2026-12-14T08:06:30.905914+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | AVAX/USD | 5.761 | 26.926 | 32.053 | +0.28% | +0.00% | 0.49x | 5.2 | 2026-12-14T08:06:30.905914+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 75/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 69.568 | 0.00753 | +0.80% | 0.68x |
| 2 | ETH/USD | 63.028 | 1486.06 | +0.34% | 0.52x |
| 3 | SOL/USD | 58.889 | 57.82 | +0.19% | 0.65x |
| 4 | NEAR/USD | 57.915 | 2.5208 | +0.27% | 0.19x |
| 5 | HYPE/USD | 57.139 | 61.78 | +0.42% | 1.00x |
| 6 | XDC/USD | 52.456 | 0.02499 | +1.05% | 3.88x |
| 7 | ALGO/USD | 51.227 | 0.09512 | +0.39% | 1.39x |
| 8 | LINK/USD | 45.343 | 7.29502 | +0.08% | 0.15x |
| 9 | SUI/USD | 40.961 | 0.5807 | +0.19% | 2.33x |
| 10 | DOT/USD | 37.252 | 0.5614 | -0.46% | 1.49x |
| 11 | TRX/USD | 37.024 | 0.277584 | +0.06% | 2.78x |
| 12 | AVAX/USD | 32.053 | 5.761 | +0.00% | 0.49x |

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

- Persisted scans: 4085; predictions: 39218; observations: 2471526.
- Matured sampled outcomes across 1/6/24/48h: 116229; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49239968836 · **Generation:** 4085 · **Legacy run:** 49239968836
**Main quote time:** 2026-12-14T08:06:37.083955+00:00 · **Legacy report time:** 2026-12-14T08:07:30.708690+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD ⭐ | 0.02499 | 72.69 | +1.05% | 3.88x | STRONG 91/100 | VERY_HIGH 79/100 | Watch |
| 2 | MON/USD | 0.00753 | 70.36 | +0.80% | 0.68x | MODERATE 55/100 | VERY_HIGH 82/100 | Watch |
| 3 | ETH/USD | 1486.06 | 59.92 | +0.34% | 0.52x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 4 | HYPE/USD ⭐ | 61.78 | 59.29 | +0.42% | 1.00x | STRONG 75/100 | HIGH 62/100 | Watch |
| 5 | ALGO/USD ⭐ | 0.09512 | 57.09 | +0.39% | 1.39x | STRONG 79/100 | HIGH 61/100 | Watch |
| 6 | SOL/USD | 57.82 | 56.32 | +0.19% | 0.65x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 7 | SUI/USD | 0.5807 | 55.20 | +0.19% | 2.33x | STRONG 73/100 | HIGH 55/100 | Watch |
| 8 | TRX/USD | 0.277584 | 52.34 | +0.06% | 2.78x | STRONG 71/100 | HIGH 60/100 | Watch |
| 9 | NEAR/USD | 2.5208 | 51.17 | +0.27% | 0.19x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 10 | DOT/USD | 0.5614 | 39.88 | -0.46% | 1.49x | WEAK 40/100 | HIGH 66/100 | Watch |
| 11 | LINK/USD | 7.29502 | 37.23 | +0.08% | 0.15x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |
| 12 | AVAX/USD | 5.761 | 26.93 | +0.00% | 0.49x | WEAK 33/100 | VERY_HIGH 75/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD ⭐ | 0.02499 | 79.37 | +1.05% | 3.88x | 2322 | STRONG 100/100 | VERY_HIGH 73/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.09525 | 60.85 | +0.39% | 1.39x | 4555 | STRONG 85/100 | HIGH 55/100 | Watch |
| 3 | HYPE/USD ⭐ | 61.74 | 55.71 | +0.42% | 1.00x | 8878 | STRONG 73/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XDC/USD, HYPE/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
