# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-02T10:36:54.666765+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53284807159
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1170d71940fd11c7ec2517481550f4c5d1bd67b4 (atomic ledger/results publication)
**Ledger generation:** 6240 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.0739 | 77.006 | 59.572 | +1.23% | +0.49% | 2.95x | 8.1 | 2027-01-02T10:36:50.581344+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.04119 | 59.492 | 42.785 | +1.05% | +0.34% | 2.57x | 2.4 | 2027-01-02T10:36:50.581344+00:00 | Not calibrated | STRONG 85/100 | HIGH 60/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.003589 | 53.439 | 57.606 | +1.82% | +0.00% | 0.58x | 11.1 | 2027-01-02T10:36:50.581344+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.75684 | 48.620 | 47.643 | +0.86% | +0.12% | 1.04x | 6.1 | 2027-01-02T10:36:50.581344+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 5 | CAP/USD | 0.089666 | 38.873 | 41.967 | +1.33% | +0.04% | 0.67x | 5.6 | 2027-01-02T10:36:50.581344+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | FIGHT/USD | 0.01589 | 22.502 | 44.725 | +5.02% | -2.90% | 0.23x | 44.2 | 2027-01-02T10:36:50.581344+00:00 | Not calibrated | WEAK 1/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 59.572 | 0.0739 | +0.49% | 2.95x |
| 2 | PUMP/USD | 57.606 | 0.003589 | +0.00% | 0.58x |
| 3 | DGAI/USD | 47.643 | 0.75684 | +0.12% | 1.04x |
| 4 | FIGHT/USD | 44.725 | 0.01589 | -2.90% | 0.23x |
| 5 | NIGHT/USD | 42.785 | 0.04119 | +0.34% | 2.57x |
| 6 | CAP/USD | 41.967 | 0.089666 | +0.04% | 0.67x |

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

- Persisted scans: 6240; predictions: 60431; observations: 3768879.
- Matured sampled outcomes across 1/6/24/48h: 189321; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 53284807159 · **Generation:** 6240 · **Legacy run:** 53284807159
**Main quote time:** 2027-01-02T10:36:54.666765+00:00 · **Legacy report time:** 2027-01-02T10:37:30.712942+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.0739 | 77.01 | +0.49% | 2.95x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.04119 | 59.49 | +0.34% | 2.57x | STRONG 95/100 | HIGH 60/100 | Consider small entry |
| 3 | PUMP/USD | 0.003589 | 53.44 | +0.00% | 0.58x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 4 | DGAI/USD ⭐ | 0.75684 | 48.62 | +0.12% | 1.04x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 5 | CAP/USD | 0.089666 | 38.87 | +0.04% | 0.67x | WEAK 39/100 | VERY_HIGH 75/100 | Watch |
| 6 | FIGHT/USD | 0.01589 | 22.50 | -2.90% | 0.23x | WEAK 1/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.07399 | 64.00 | +0.49% | 2.95x | 10575 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.04119 | 56.07 | +0.34% | 2.57x | 6156 | STRONG 93/100 | HIGH 60/100 | Consider small entry |
| 3 | DGAI/USD ⭐ | 0.7573 | 42.36 | +0.12% | 1.04x | 40755 | MODERATE 51/100 | HIGH 68/100 | Watch |

**Same-run overlap:** STRK/USD, NIGHT/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
