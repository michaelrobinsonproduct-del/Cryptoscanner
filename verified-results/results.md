# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-02T01:52:43.694380+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53231277635
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9a8b3b359c921b380f22b580d5e311cb16ccba79 (atomic ledger/results publication)
**Ledger generation:** 6205 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 146.162 | 62.849 | 62.921 | +1.13% | +0.30% | 0.84x | 0.0 | 2027-01-02T01:52:39.680369+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 2 | CAP/USD | 0.088913 | 36.371 | 29.054 | +0.47% | +1.26% | 1.10x | 17.2 | 2027-01-02T01:52:39.680369+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | POPCAT/USD | 0.03031 | 29.459 | 37.199 | +1.13% | -0.66% | 0.55x | 13.2 | 2027-01-02T01:52:39.680369+00:00 | Not calibrated | WEAK 15/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | ZBCN/USD | 0.001282 | 23.228 | 29.115 | +0.87% | +0.16% | 0.33x | 15.6 | 2027-01-02T01:52:39.680369+00:00 | Not calibrated | WEAK 27/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | GRASS/USD | 0.3421 | 17.385 | 26.541 | +0.44% | -0.15% | 0.16x | 17.6 | 2027-01-02T01:52:39.680369+00:00 | Not calibrated | WEAK 9/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 62.921 | 146.162 | +0.30% | 0.84x |
| 2 | POPCAT/USD | 37.199 | 0.03031 | -0.66% | 0.55x |
| 3 | ZBCN/USD | 29.115 | 0.001282 | +0.16% | 0.33x |
| 4 | CAP/USD | 29.054 | 0.088913 | +1.26% | 1.10x |
| 5 | GRASS/USD | 26.541 | 0.3421 | -0.15% | 0.16x |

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

- Persisted scans: 6205; predictions: 60276; observations: 3747669.
- Matured sampled outcomes across 1/6/24/48h: 188057; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1409 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53231277635 · **Generation:** 6205 · **Legacy run:** 53231277635
**Main quote time:** 2027-01-02T01:52:43.694380+00:00 · **Legacy report time:** 2027-01-02T01:53:33.108264+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 146.162 | 62.85 | +0.30% | 0.84x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 2 | CAP/USD ⭐ | 0.088913 | 36.37 | +1.26% | 1.10x | MODERATE 58/100 | VERY_HIGH 73/100 | Watch |
| 3 | POPCAT/USD | 0.03031 | 29.46 | -0.66% | 0.55x | WEAK 15/100 | EXTREME 87/100 | Do nothing |
| 4 | ZBCN/USD | 0.001282 | 23.23 | +0.16% | 0.33x | WEAK 27/100 | EXTREME 88/100 | Do nothing |
| 5 | GRASS/USD | 0.3421 | 17.39 | -0.15% | 0.16x | WEAK 9/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.088754 | 32.32 | +1.26% | 1.10x | 10528 | MODERATE 56/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
