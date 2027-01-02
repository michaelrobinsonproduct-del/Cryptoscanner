# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-02T13:22:29.678607+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53302390943
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e50c5a95acf9ef7cee529c06c6c9dfd765fce5fe (atomic ledger/results publication)
**Ledger generation:** 6252 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003538 | 54.263 | 49.827 | +0.37% | +0.17% | 1.36x | 5.6 | 2027-01-02T13:22:24.748158+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |
| 2 | STRK/USD | 0.07373 | 51.954 | 55.907 | +1.00% | +0.37% | 0.42x | 12.2 | 2027-01-02T13:22:24.748158+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.7556 | 39.484 | 41.376 | +0.69% | -0.39% | 1.01x | 16.2 | 2027-01-02T13:22:24.748158+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 4 | WLD/USD | 0.2189 | 31.060 | 40.154 | +1.77% | -0.05% | 0.11x | 18.3 | 2027-01-02T13:22:24.748158+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 5 | NIGHT/USD | 0.0409 | 30.142 | 37.880 | +0.34% | +0.00% | 0.23x | 2.4 | 2027-01-02T13:22:24.748158+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | CAP/USD | 0.088861 | 29.592 | 35.897 | +0.42% | -0.75% | 0.75x | 4.5 | 2027-01-02T13:22:24.748158+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 55.907 | 0.07373 | +0.37% | 0.42x |
| 2 | PUMP/USD | 49.827 | 0.003538 | +0.17% | 1.36x |
| 3 | DGAI/USD | 41.376 | 0.7556 | -0.39% | 1.01x |
| 4 | WLD/USD | 40.154 | 0.2189 | -0.05% | 0.11x |
| 5 | NIGHT/USD | 37.880 | 0.0409 | +0.00% | 0.23x |
| 6 | CAP/USD | 35.897 | 0.088861 | -0.75% | 0.75x |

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

- Persisted scans: 6252; predictions: 60509; observations: 3776151.
- Matured sampled outcomes across 1/6/24/48h: 189716; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1409 (sampled only; not a success-rate estimate).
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

**Writer:** 53302390943 · **Generation:** 6252 · **Legacy run:** 53302390943
**Main quote time:** 2027-01-02T13:22:29.678607+00:00 · **Legacy report time:** 2027-01-02T13:23:13.249220+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003538 | 54.26 | +0.17% | 1.36x | STRONG 72/100 | HIGH 55/100 | Watch |
| 2 | STRK/USD | 0.07373 | 51.95 | +0.37% | 0.42x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 3 | DGAI/USD | 0.7556 | 39.48 | -0.39% | 1.01x | WEAK 25/100 | VERY_HIGH 74/100 | Do nothing |
| 4 | WLD/USD | 0.2189 | 31.06 | -0.05% | 0.11x | WEAK 16/100 | VERY_HIGH 82/100 | Do nothing |
| 5 | NIGHT/USD | 0.0409 | 30.14 | +0.00% | 0.23x | WEAK 35/100 | VERY_HIGH 70/100 | Watch |
| 6 | CAP/USD | 0.088861 | 29.59 | -0.75% | 0.75x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003538 | 40.41 | +0.17% | 1.36x | 8500 | MODERATE 65/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
