# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T12:22:01.163043+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51783388856
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 25e078e6f0b1bcb9cc8ec8d292b330400586433f (atomic ledger/results publication)
**Ledger generation:** 5376 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03912 | 100.542 | 85.670 | +7.74% | -0.03% | 4.23x | 2.6 | 2026-12-25T12:21:53.964908+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | DGAI/USD | 0.7016 | 79.435 | 78.140 | +6.59% | +0.30% | 0.98x | 20.3 | 2026-12-25T12:21:53.964908+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | SUI/USD | 0.5991 | 77.562 | 72.289 | +2.71% | -0.05% | 1.55x | 3.3 | 2026-12-25T12:21:53.964908+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ETH/USD | 1608.96 | 74.356 | 76.748 | +3.11% | -0.12% | 0.82x | 0.1 | 2026-12-25T12:21:53.964908+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XRP/USD | 0.82815 | 69.616 | 69.995 | +2.19% | -0.32% | 1.12x | 0.6 | 2026-12-25T12:21:53.964908+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 6 | SOL/USD | 62.19 | 68.794 | 65.636 | +1.63% | -0.21% | 1.42x | 1.6 | 2026-12-25T12:21:53.964908+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0509323 | 68.086 | 64.621 | +1.51% | -0.09% | 1.39x | 1.9 | 2026-12-25T12:21:53.964908+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 8 | AAVE/USD | 98.48 | 64.817 | 66.110 | +4.40% | -0.77% | 1.26x | 5.1 | 2026-12-25T12:21:53.964908+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XBT/USD | 50189.1 | 64.580 | 69.309 | +2.05% | -0.20% | 0.63x | 0.0 | 2026-12-25T12:21:53.964908+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XMR/USD | 392.48 | 64.267 | 66.848 | +2.17% | +0.16% | 0.66x | 6.6 | 2026-12-25T12:21:53.964908+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5804 | 59.669 | 61.399 | +3.83% | +0.31% | 0.67x | 1.7 | 2026-12-25T12:21:53.964908+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | NEAR/USD | 2.2788 | 58.755 | 64.975 | +1.52% | +0.12% | 0.32x | 1.3 | 2026-12-25T12:21:53.964908+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 85.670 | 0.03912 | -0.03% | 4.23x |
| 2 | DGAI/USD | 78.140 | 0.7016 | +0.30% | 0.98x |
| 3 | ETH/USD | 76.748 | 1608.96 | -0.12% | 0.82x |
| 4 | SUI/USD | 72.289 | 0.5991 | -0.05% | 1.55x |
| 5 | XRP/USD | 69.995 | 0.82815 | -0.32% | 1.12x |
| 6 | XBT/USD | 69.309 | 50189.1 | -0.20% | 0.63x |
| 7 | XMR/USD | 66.848 | 392.48 | +0.16% | 0.66x |
| 8 | AAVE/USD | 66.110 | 98.48 | -0.77% | 1.26x |
| 9 | SOL/USD | 65.636 | 62.19 | -0.21% | 1.42x |
| 10 | NEAR/USD | 64.975 | 2.2788 | +0.12% | 0.32x |
| 11 | XDG/USD | 64.621 | 0.0509323 | -0.09% | 1.39x |
| 12 | DOT/USD | 61.399 | 0.5804 | +0.31% | 0.67x |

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

- Persisted scans: 5376; predictions: 52210; observations: 3246538.
- Matured sampled outcomes across 1/6/24/48h: 155379; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51783388856 · **Generation:** 5376 · **Legacy run:** 51783388856
**Main quote time:** 2026-12-25T12:22:01.163043+00:00 · **Legacy report time:** 2026-12-25T12:22:31.743965+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03912 | 100.54 | -0.03% | 4.23x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | DGAI/USD | 0.7016 | 79.44 | +0.30% | 0.98x | MODERATE 60/100 | VERY_HIGH 74/100 | Watch |
| 3 | SUI/USD | 0.5991 | 77.56 | -0.05% | 1.55x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 4 | ETH/USD | 1608.96 | 74.36 | -0.12% | 0.82x | WEAK 42/100 | HIGH 68/100 | Watch |
| 5 | XRP/USD | 0.82815 | 69.62 | -0.32% | 1.12x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 6 | SOL/USD | 62.19 | 68.79 | -0.21% | 1.42x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 7 | XDG/USD | 0.0509323 | 68.09 | -0.09% | 1.39x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 8 | AAVE/USD | 98.48 | 64.82 | -0.77% | 1.26x | WEAK 42/100 | HIGH 61/100 | Watch |
| 9 | XBT/USD | 50189.1 | 64.58 | -0.20% | 0.63x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 10 | XMR/USD | 392.48 | 64.27 | +0.16% | 0.66x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 11 | DOT/USD | 0.5804 | 59.67 | +0.31% | 0.67x | MODERATE 60/100 | VERY_HIGH 75/100 | Watch |
| 12 | NEAR/USD | 2.2788 | 58.75 | +0.12% | 0.32x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CRV/USD | 0.13994 | 74.10 | +0.27% | 1.40x | 4010 | STRONG 77/100 | HIGH 66/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
