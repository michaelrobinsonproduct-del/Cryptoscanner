# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-02T07:21:46.235269+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53264876704
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 01f42f2257b032a470c7c14ba5991ea4581442f1 (atomic ledger/results publication)
**Ledger generation:** 6227 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.07614 | 71.431 | 74.849 | +4.30% | +0.75% | 0.28x | 19.7 | 2027-01-02T07:21:42.557259+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | MON/USD | 0.00923 | 65.532 | 62.925 | +4.77% | +0.88% | 0.82x | 10.8 | 2027-01-02T07:21:42.557259+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.04113 | 54.947 | 41.873 | +0.91% | +0.15% | 2.23x | 2.4 | 2027-01-02T07:21:42.557259+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 4 | CAP/USD | 0.088942 | 51.031 | 36.818 | +0.51% | -0.16% | 35.10x | 2.9 | 2027-01-02T07:21:42.557259+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 5 | TAO/USD | 145.9158 | 50.154 | 55.422 | +0.96% | -0.30% | 0.62x | 12.6 | 2027-01-02T07:21:42.557259+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | DGAI/USD | 0.76253 | 45.972 | 43.061 | +1.62% | +0.46% | 1.06x | 26.7 | 2027-01-02T07:21:42.557259+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 74.849 | 0.07614 | +0.75% | 0.28x |
| 2 | MON/USD | 62.925 | 0.00923 | +0.88% | 0.82x |
| 3 | TAO/USD | 55.422 | 145.9158 | -0.30% | 0.62x |
| 4 | DGAI/USD | 43.061 | 0.76253 | +0.46% | 1.06x |
| 5 | NIGHT/USD | 41.873 | 0.04113 | +0.15% | 2.23x |
| 6 | CAP/USD | 36.818 | 0.088942 | -0.16% | 35.10x |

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

- Persisted scans: 6227; predictions: 60351; observations: 3761001.
- Matured sampled outcomes across 1/6/24/48h: 188884; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 53264876704 · **Generation:** 6227 · **Legacy run:** 53264876704
**Main quote time:** 2027-01-02T07:21:46.235269+00:00 · **Legacy report time:** 2027-01-02T07:22:22.091896+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.07614 | 71.43 | +0.75% | 0.28x | MODERATE 61/100 | VERY_HIGH 76/100 | Watch |
| 2 | MON/USD | 0.00923 | 65.53 | +0.88% | 0.82x | MODERATE 58/100 | VERY_HIGH 73/100 | Watch |
| 3 | NIGHT/USD ⭐ | 0.04113 | 54.95 | +0.15% | 2.23x | STRONG 82/100 | HIGH 55/100 | Watch |
| 4 | CAP/USD | 0.088942 | 51.03 | -0.16% | 35.10x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 5 | TAO/USD | 145.9158 | 50.15 | -0.30% | 0.62x | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | DGAI/USD ⭐ | 0.76253 | 45.97 | +0.46% | 1.06x | MODERATE 58/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04115 | 53.04 | +0.15% | 2.23x | 6156 | STRONG 82/100 | HIGH 55/100 | Watch |
| 2 | DGAI/USD ⭐ | 0.76221 | 51.55 | +0.46% | 1.06x | 40545 | MODERATE 61/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** NIGHT/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
