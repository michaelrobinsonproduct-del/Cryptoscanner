# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T20:31:41.976022+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53194686056
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a8560d9f4eec0ed97ffebf3b44d5b5521c8e0138 (atomic ledger/results publication)
**Ledger generation:** 6183 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 38.39 | 102.183 | 98.567 | +10.51% | +0.73% | 0.99x | 2.9 | 2027-01-01T20:31:33.607592+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.6609 | 97.050 | 96.801 | +6.55% | -0.64% | 1.35x | 6.4 | 2027-01-01T20:31:33.607592+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1299 | 91.262 | 78.936 | +6.30% | -0.53% | 4.48x | 15.4 | 2027-01-01T20:31:33.607592+00:00 | Not calibrated | STRONG 71/100 | HIGH 67/100 | Watch | WATCH |
| 4 | HYPE/USD | 72.52 | 81.638 | 79.028 | +3.63% | -0.17% | 1.34x | 2.8 | 2027-01-01T20:31:33.607592+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 5 | USELESS/USD | 0.10406 | 71.011 | 76.944 | +7.16% | -0.92% | 0.86x | 15.4 | 2027-01-01T20:31:33.607592+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.04234 | 68.805 | 64.941 | +4.36% | +0.00% | 1.39x | 2.4 | 2027-01-01T20:31:33.607592+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |
| 7 | SOL/USD | 60.46 | 68.475 | 62.728 | +1.22% | -0.25% | 1.70x | 1.7 | 2027-01-01T20:31:33.607592+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 8 | DGAI/USD | 0.76565 | 67.688 | 68.793 | +4.97% | -0.25% | 1.01x | 21.4 | 2027-01-01T20:31:33.607592+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 9 | ETH/USD | 1604.88 | 58.914 | 58.207 | +0.46% | -0.28% | 1.21x | 0.1 | 2027-01-01T20:31:33.607592+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 10 | ZEC/USD | 1021.45 | 56.372 | 61.124 | +1.02% | -0.38% | 0.71x | 2.1 | 2027-01-01T20:31:33.607592+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XRP/USD | 0.7468 | 55.657 | 62.341 | +1.09% | -0.28% | 0.47x | 0.5 | 2027-01-01T20:31:33.607592+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | PUMP/USD | 0.003782 | 55.159 | 62.874 | +3.00% | -0.26% | 0.36x | 7.9 | 2027-01-01T20:31:33.607592+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 98.567 | 38.39 | +0.73% | 0.99x |
| 2 | NEAR/USD | 96.801 | 2.6609 | -0.64% | 1.35x |
| 3 | HYPE/USD | 79.028 | 72.52 | -0.17% | 1.34x |
| 4 | ENA/USD | 78.936 | 0.1299 | -0.53% | 4.48x |
| 5 | USELESS/USD | 76.944 | 0.10406 | -0.92% | 0.86x |
| 6 | DGAI/USD | 68.793 | 0.76565 | -0.25% | 1.01x |
| 7 | NIGHT/USD | 64.941 | 0.04234 | +0.00% | 1.39x |
| 8 | PUMP/USD | 62.874 | 0.003782 | -0.26% | 0.36x |
| 9 | SOL/USD | 62.728 | 60.46 | -0.25% | 1.70x |
| 10 | XRP/USD | 62.341 | 0.7468 | -0.28% | 0.47x |
| 11 | ZEC/USD | 61.124 | 1021.45 | -0.38% | 0.71x |
| 12 | ETH/USD | 58.207 | 1604.88 | -0.28% | 1.21x |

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

- Persisted scans: 6183; predictions: 60087; observations: 3734337.
- Matured sampled outcomes across 1/6/24/48h: 187068; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1407 (sampled only; not a success-rate estimate).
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

**Writer:** 53194686056 · **Generation:** 6183 · **Legacy run:** 53194686056
**Main quote time:** 2027-01-01T20:31:41.976022+00:00 · **Legacy report time:** 2027-01-01T20:32:16.738517+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 38.39 | 102.18 | +0.73% | 0.99x | STRONG 80/100 | HIGH 62/100 | Watch |
| 2 | NEAR/USD | 2.6609 | 97.05 | -0.64% | 1.35x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | ENA/USD | 0.1299 | 91.26 | -0.53% | 4.48x | STRONG 71/100 | HIGH 67/100 | Watch |
| 4 | HYPE/USD | 72.52 | 81.64 | -0.17% | 1.34x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 5 | USELESS/USD | 0.10406 | 71.01 | -0.92% | 0.86x | WEAK 36/100 | VERY_HIGH 74/100 | Watch |
| 6 | NIGHT/USD | 0.04234 | 68.80 | +0.00% | 1.39x | MODERATE 69/100 | HIGH 60/100 | Watch |
| 7 | SOL/USD | 60.46 | 68.48 | -0.25% | 1.70x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 8 | DGAI/USD | 0.76565 | 67.69 | -0.25% | 1.01x | WEAK 34/100 | VERY_HIGH 80/100 | Do nothing |
| 9 | ETH/USD | 1604.88 | 58.91 | -0.28% | 1.21x | WEAK 39/100 | HIGH 68/100 | Watch |
| 10 | ZEC/USD | 1021.45 | 56.37 | -0.38% | 0.71x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XRP/USD | 0.7468 | 55.66 | -0.28% | 0.47x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | PUMP/USD | 0.003782 | 55.16 | -0.26% | 0.36x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |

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
