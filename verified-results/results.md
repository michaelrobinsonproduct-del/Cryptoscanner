# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T01:18:18.916969+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47009906195
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 8d6abc56779d94e11ba39a0f570e733442bf6cfd (atomic ledger/results publication)
**Ledger generation:** 2799 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00916 | 67.600 | 49.846 | +1.22% | +0.55% | 4.30x | 10.9 | 2026-12-03T01:18:10.198073+00:00 | Not calibrated | STRONG 84/100 | HIGH 61/100 | Watch | WATCH |
| 2 | APE/USD | 0.05796 | 60.049 | 53.641 | +3.32% | +2.64% | 0.32x | 10.3 | 2026-12-03T01:18:10.198073+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 3 | SOL/USD | 70.88 | 56.912 | 58.267 | +0.57% | -0.14% | 0.94x | 1.4 | 2026-12-03T01:18:10.198073+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 4 | ETH/USD | 1654.86 | 55.459 | 59.007 | +0.58% | -0.12% | 0.70x | 0.1 | 2026-12-03T01:18:10.198073+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | PEARL/USD | 1.515 | 50.647 | 52.824 | +3.52% | -0.02% | 0.79x | 10.6 | 2026-12-03T01:18:10.198073+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 6 | XBT/USD | 59137.6 | 50.100 | 58.222 | +0.46% | -0.17% | 0.27x | 0.0 | 2026-12-03T01:18:10.198073+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | NIGHT/USD | 0.04784 | 46.026 | 41.774 | +0.34% | +0.06% | 1.39x | 8.4 | 2026-12-03T01:18:10.198073+00:00 | Not calibrated | MODERATE 58/100 | HIGH 55/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.368e-06 | 42.463 | 40.840 | +0.48% | -0.30% | 1.31x | 5.9 | 2026-12-03T01:18:10.198073+00:00 | Not calibrated | WEAK 41/100 | HIGH 61/100 | Watch | WATCH |
| 9 | UNI/USD | 4.7777 | 41.467 | 42.041 | +0.95% | -0.40% | 1.14x | 3.8 | 2026-12-03T01:18:10.198073+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | OP/USD | 0.07235 | 30.889 | 35.950 | +0.95% | -0.22% | 0.60x | 4.1 | 2026-12-03T01:18:10.198073+00:00 | Not calibrated | WEAK 20/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | AVAX/USD | 6.393 | 30.235 | 33.802 | +0.27% | -0.12% | 0.71x | 4.7 | 2026-12-03T01:18:10.198073+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | DOT/USD | 0.6606 | 29.313 | 31.861 | +0.29% | -0.30% | 0.90x | 6.1 | 2026-12-03T01:18:10.198073+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 59.007 | 1654.86 | -0.12% | 0.70x |
| 2 | SOL/USD | 58.267 | 70.88 | -0.14% | 0.94x |
| 3 | XBT/USD | 58.222 | 59137.6 | -0.17% | 0.27x |
| 4 | APE/USD | 53.641 | 0.05796 | +2.64% | 0.32x |
| 5 | PEARL/USD | 52.824 | 1.515 | -0.02% | 0.79x |
| 6 | MON/USD | 49.846 | 0.00916 | +0.55% | 4.30x |
| 7 | UNI/USD | 42.041 | 4.7777 | -0.40% | 1.14x |
| 8 | NIGHT/USD | 41.774 | 0.04784 | +0.06% | 1.39x |
| 9 | PEPE/USD | 40.840 | 3.368e-06 | -0.30% | 1.31x |
| 10 | OP/USD | 35.950 | 0.07235 | -0.22% | 0.60x |
| 11 | AVAX/USD | 33.802 | 6.393 | -0.12% | 0.71x |
| 12 | DOT/USD | 31.861 | 0.6606 | -0.30% | 0.90x |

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

- Persisted scans: 2799; predictions: 25629; observations: 1697479.
- Matured sampled outcomes across 1/6/24/48h: 71267; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 358 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47009906195 · **Generation:** 2799 · **Legacy run:** 47009906195
**Main quote time:** 2026-12-03T01:18:18.916969+00:00 · **Legacy report time:** 2026-12-03T01:19:09.483080+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00916 | 67.60 | +0.55% | 4.30x | STRONG 94/100 | HIGH 61/100 | Consider small entry |
| 2 | APE/USD | 0.05796 | 60.05 | +2.64% | 0.32x | MODERATE 55/100 | VERY_HIGH 81/100 | Watch |
| 3 | SOL/USD | 70.88 | 56.91 | -0.14% | 0.94x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 4 | ETH/USD | 1654.86 | 55.46 | -0.12% | 0.70x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | PEARL/USD | 1.515 | 50.65 | -0.02% | 0.79x | WEAK 25/100 | VERY_HIGH 79/100 | Do nothing |
| 6 | XBT/USD | 59137.6 | 50.10 | -0.17% | 0.27x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | NIGHT/USD ⭐ | 0.04784 | 46.03 | +0.06% | 1.39x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 8 | PEPE/USD | 3.368e-06 | 42.46 | -0.30% | 1.31x | WEAK 41/100 | HIGH 61/100 | Watch |
| 9 | UNI/USD | 4.7777 | 41.47 | -0.40% | 1.14x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 10 | OP/USD | 0.07235 | 30.89 | -0.22% | 0.60x | WEAK 20/100 | EXTREME 88/100 | Do nothing |
| 11 | AVAX/USD | 6.393 | 30.23 | -0.12% | 0.71x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | DOT/USD | 0.6606 | 29.31 | -0.30% | 0.90x | WEAK 20/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00917 | 57.66 | +0.55% | 4.30x | 14839 | STRONG 89/100 | HIGH 61/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.04783 | 42.35 | +0.06% | 1.39x | 13026 | MODERATE 66/100 | HIGH 55/100 | Watch |

**Same-run overlap:** MON/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
