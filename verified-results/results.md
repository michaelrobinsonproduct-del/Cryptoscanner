# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T19:36:04.501682+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50138690365
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1245047bd89cdb973a428c9f0c1e2a6b3e44a191 (atomic ledger/results publication)
**Ledger generation:** 4519 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SUI/USD | 0.5764 | 115.786 | 99.133 | +9.39% | +0.33% | 4.79x | 1.7 | 2026-12-17T19:35:57.478102+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XLM/USD | 0.121469 | 111.637 | 98.648 | +7.10% | +0.04% | 2.28x | 2.1 | 2026-12-17T19:35:57.478102+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10403 | 111.636 | 96.636 | +7.68% | +0.00% | 8.74x | 6.7 | 2026-12-17T19:35:57.478102+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XRP/USD | 0.78064 | 99.070 | 99.936 | +6.54% | +0.26% | 0.78x | 0.1 | 2026-12-17T19:35:57.478102+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ETH/USD | 1484.49 | 97.310 | 99.966 | +9.25% | -0.27% | 0.87x | 0.1 | 2026-12-17T19:35:57.478102+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 6 | TAO/USD | 163.9102 | 97.014 | 98.779 | +8.39% | -0.03% | 0.84x | 2.4 | 2026-12-17T19:35:57.478102+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 7 | DOT/USD | 0.5816 | 96.621 | 86.823 | +8.98% | +0.38% | 1.79x | 1.7 | 2026-12-17T19:35:57.478102+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | SOL/USD | 57.72 | 94.845 | 99.133 | +6.59% | -0.48% | 0.81x | 1.7 | 2026-12-17T19:35:57.478102+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 9 | ADA/USD | 0.129868 | 94.767 | 97.536 | +7.82% | -0.10% | 0.77x | 4.9 | 2026-12-17T19:35:57.478102+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.907e-06 | 94.751 | 96.184 | +7.54% | -0.23% | 0.97x | 2.6 | 2026-12-17T19:35:57.478102+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 11 | LINK/USD | 7.61525 | 92.420 | 98.431 | +9.48% | -0.07% | 0.44x | 3.1 | 2026-12-17T19:35:57.478102+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | LTC/USD | 41.63 | 89.631 | 77.619 | +3.40% | -0.60% | 7.73x | 2.4 | 2026-12-17T19:35:57.478102+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 99.966 | 1484.49 | -0.27% | 0.87x |
| 2 | XRP/USD | 99.936 | 0.78064 | +0.26% | 0.78x |
| 3 | SOL/USD | 99.133 | 57.72 | -0.48% | 0.81x |
| 4 | SUI/USD | 99.133 | 0.5764 | +0.33% | 4.79x |
| 5 | TAO/USD | 98.779 | 163.9102 | -0.03% | 0.84x |
| 6 | XLM/USD | 98.648 | 0.121469 | +0.04% | 2.28x |
| 7 | LINK/USD | 98.431 | 7.61525 | -0.07% | 0.44x |
| 8 | ADA/USD | 97.536 | 0.129868 | -0.10% | 0.77x |
| 9 | ALGO/USD | 96.636 | 0.10403 | +0.00% | 8.74x |
| 10 | PEPE/USD | 96.184 | 3.907e-06 | -0.23% | 0.97x |
| 11 | DOT/USD | 86.823 | 0.5816 | +0.38% | 1.79x |
| 12 | LTC/USD | 77.619 | 41.63 | -0.60% | 7.73x |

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

- Persisted scans: 4519; predictions: 44100; observations: 2731380.
- Matured sampled outcomes across 1/6/24/48h: 130890; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 984 (sampled only; not a success-rate estimate).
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

**Writer:** 50138690365 · **Generation:** 4519 · **Legacy run:** 50138690365
**Main quote time:** 2026-12-17T19:36:04.501682+00:00 · **Legacy report time:** 2026-12-17T19:36:30.296577+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD ⭐ | 0.5764 | 115.79 | +0.33% | 4.79x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XLM/USD | 0.121469 | 111.64 | +0.04% | 2.28x | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | ALGO/USD | 0.10403 | 111.64 | +0.00% | 8.74x | STRONG 95/100 | HIGH 55/100 | Watch |
| 4 | XRP/USD | 0.78064 | 99.07 | +0.26% | 0.78x | STRONG 80/100 | HIGH 62/100 | Watch |
| 5 | ETH/USD | 1484.49 | 97.31 | -0.27% | 0.87x | MODERATE 54/100 | HIGH 68/100 | Watch |
| 6 | TAO/USD | 163.9102 | 97.01 | -0.03% | 0.84x | MODERATE 54/100 | HIGH 68/100 | Watch |
| 7 | DOT/USD ⭐ | 0.5816 | 96.62 | +0.38% | 1.79x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | SOL/USD | 57.72 | 94.84 | -0.48% | 0.81x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 9 | ADA/USD | 0.129868 | 94.77 | -0.10% | 0.77x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 10 | PEPE/USD | 3.907e-06 | 94.75 | -0.23% | 0.97x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 11 | LINK/USD | 7.61525 | 92.42 | -0.07% | 0.44x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 12 | LTC/USD | 41.63 | 89.63 | -0.60% | 7.73x | STRONG 75/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD ⭐ | 0.577 | 100.00 | +0.33% | 4.79x | 8387 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DOT/USD ⭐ | 0.5823 | 93.48 | +0.38% | 1.79x | 13256 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** SUI/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
