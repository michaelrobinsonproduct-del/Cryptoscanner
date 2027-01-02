# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-02T11:21:57.262500+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53289505724
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 59c31540ce508fcad9837ea22e8f210b191935a8 (atomic ledger/results publication)
**Ledger generation:** 6244 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.07426 | 83.315 | 63.040 | +1.73% | +1.39% | 2.33x | 8.1 | 2027-01-02T11:21:52.726476+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.1083 | 79.074 | 61.090 | +1.59% | +2.61% | 1.49x | 10.1 | 2027-01-02T11:21:52.726476+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | GRASS/USD | 0.3641 | 64.828 | 69.361 | +6.90% | +0.14% | 0.48x | 16.5 | 2027-01-02T11:21:52.726476+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.003552 | 63.725 | 50.269 | +0.77% | -0.31% | 2.55x | 11.2 | 2027-01-02T11:21:52.726476+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.04131 | 60.671 | 44.839 | +1.35% | +0.56% | 2.30x | 2.4 | 2027-01-02T11:21:52.726476+00:00 | Not calibrated | STRONG 85/100 | HIGH 60/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.7594 | 50.372 | 47.168 | +1.20% | +0.26% | 1.19x | 11.9 | 2027-01-02T11:21:52.726476+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |
| 7 | CAP/USD | 0.0897 | 32.096 | 37.498 | +1.36% | +0.28% | 0.32x | 15.1 | 2027-01-02T11:21:52.726476+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | GRASS/USD | 69.361 | 0.3641 | +0.14% | 0.48x |
| 2 | STRK/USD | 63.040 | 0.07426 | +1.39% | 2.33x |
| 3 | ALGO/USD | 61.090 | 0.1083 | +2.61% | 1.49x |
| 4 | PUMP/USD | 50.269 | 0.003552 | -0.31% | 2.55x |
| 5 | DGAI/USD | 47.168 | 0.7594 | +0.26% | 1.19x |
| 6 | NIGHT/USD | 44.839 | 0.04131 | +0.56% | 2.30x |
| 7 | CAP/USD | 37.498 | 0.0897 | +0.28% | 0.32x |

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

- Persisted scans: 6244; predictions: 60456; observations: 3771303.
- Matured sampled outcomes across 1/6/24/48h: 189435; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 53289505724 · **Generation:** 6244 · **Legacy run:** 53289505724
**Main quote time:** 2027-01-02T11:21:57.262500+00:00 · **Legacy report time:** 2027-01-02T11:22:35.349664+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.07426 | 83.31 | +1.39% | 2.33x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.1083 | 79.07 | +2.61% | 1.49x | STRONG 90/100 | HIGH 61/100 | Watch |
| 3 | GRASS/USD | 0.3641 | 64.83 | +0.14% | 0.48x | MODERATE 47/100 | VERY_HIGH 81/100 | Watch |
| 4 | PUMP/USD | 0.003552 | 63.72 | -0.31% | 2.55x | MODERATE 57/100 | HIGH 67/100 | Watch |
| 5 | NIGHT/USD ⭐ | 0.04131 | 60.67 | +0.56% | 2.30x | STRONG 95/100 | HIGH 60/100 | Consider small entry |
| 6 | DGAI/USD ⭐ | 0.7594 | 50.37 | +0.26% | 1.19x | MODERATE 65/100 | HIGH 68/100 | Watch |
| 7 | CAP/USD | 0.0897 | 32.10 | +0.28% | 0.32x | WEAK 41/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.07426 | 67.21 | +1.39% | 2.33x | 10587 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.1083 | 65.94 | +2.61% | 1.49x | 7454 | STRONG 83/100 | HIGH 61/100 | Watch |
| 3 | NIGHT/USD ⭐ | 0.04131 | 59.21 | +0.56% | 2.30x | 6115 | STRONG 95/100 | HIGH 60/100 | Consider small entry |
| 4 | DGAI/USD ⭐ | 0.7587 | 45.64 | +0.26% | 1.19x | 40772 | MODERATE 63/100 | HIGH 68/100 | Watch |

**Same-run overlap:** STRK/USD, ALGO/USD, NIGHT/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
