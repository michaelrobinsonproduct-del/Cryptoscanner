# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-02T06:32:29.975664+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53259838175
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 68e76f07c9db1fc03e047c35801a9f61e5174f21 (atomic ledger/results publication)
**Ledger generation:** 6224 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 10.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.07722 | 104.843 | 85.715 | +5.78% | +2.83% | 1.50x | 19.4 | 2027-01-02T06:32:26.276602+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Watch | WATCH |
| 2 | TAO/USD | 146.4048 | 53.421 | 59.818 | +1.30% | -0.02% | 0.37x | 8.6 | 2027-01-02T06:32:26.276602+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | MON/USD | 0.00911 | 51.770 | 47.601 | +3.41% | +0.33% | 1.25x | 22.0 | 2027-01-02T06:32:26.276602+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04097 | 46.932 | 39.082 | +0.52% | +0.64% | 1.47x | 2.4 | 2027-01-02T06:32:26.276602+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 85.715 | 0.07722 | +2.83% | 1.50x |
| 2 | TAO/USD | 59.818 | 146.4048 | -0.02% | 0.37x |
| 3 | MON/USD | 47.601 | 0.00911 | +0.33% | 1.25x |
| 4 | NIGHT/USD | 39.082 | 0.04097 | +0.64% | 1.47x |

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

- Persisted scans: 6224; predictions: 60335; observations: 3759183.
- Matured sampled outcomes across 1/6/24/48h: 188770; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 53259838175 · **Generation:** 6224 · **Legacy run:** 53259838175
**Main quote time:** 2027-01-02T06:32:29.975664+00:00 · **Legacy report time:** 2027-01-02T06:33:21.953943+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.07722 | 104.84 | +2.83% | 1.50x | STRONG 100/100 | HIGH 61/100 | Watch |
| 2 | TAO/USD | 146.4048 | 53.42 | -0.02% | 0.37x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | MON/USD ⭐ | 0.00911 | 51.77 | +0.33% | 1.25x | MODERATE 61/100 | VERY_HIGH 72/100 | Watch |
| 4 | NIGHT/USD ⭐ | 0.04097 | 46.93 | +0.64% | 1.47x | STRONG 78/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.07746 | 94.99 | +2.83% | 1.50x | 9792 | STRONG 97/100 | HIGH 61/100 | Watch |
| 2 | MON/USD ⭐ | 0.00911 | 67.72 | +0.33% | 1.25x | 3282 | STRONG 74/100 | HIGH 66/100 | Watch |
| 3 | NIGHT/USD ⭐ | 0.04099 | 36.57 | +0.64% | 1.47x | 6035 | MODERATE 68/100 | HIGH 61/100 | Watch |

**Same-run overlap:** STRK/USD, MON/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
