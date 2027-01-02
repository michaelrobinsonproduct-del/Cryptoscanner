# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-02T09:07:23.582396+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53275410710
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** db10778cd7e90a05199295f3caad3087ece66794 (atomic ledger/results publication)
**Ledger generation:** 6234 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 9.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.090933 | 71.251 | 53.408 | +2.76% | +0.57% | 20.16x | 1.9 | 2027-01-02T09:07:20.412496+00:00 | Not calibrated | STRONG 91/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | STRK/USD | 0.07397 | 68.512 | 55.501 | +1.33% | +1.46% | 1.57x | 17.6 | 2027-01-02T09:07:20.412496+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.003548 | 61.163 | 49.768 | +0.65% | +0.54% | 1.87x | 8.5 | 2027-01-02T09:07:20.412496+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 4 | CRV/USD | 0.1233 | 54.555 | 38.130 | +1.33% | +0.28% | 5.67x | 11.4 | 2027-01-02T09:07:20.412496+00:00 | Not calibrated | STRONG 77/100 | HIGH 66/100 | Watch | WATCH |
| 5 | GRASS/USD | 0.3557 | 50.641 | 53.622 | +4.43% | +1.14% | 0.13x | 19.6 | 2027-01-02T09:07:20.412496+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.76089 | 38.666 | 38.966 | +1.40% | -0.08% | 1.01x | 31.5 | 2027-01-02T09:07:20.412496+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 7 | MON/USD | 0.0089 | 20.010 | 31.319 | +1.02% | -1.01% | 0.37x | 22.5 | 2027-01-02T09:07:20.412496+00:00 | Not calibrated | WEAK 5/100 | EXTREME 97/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 55.501 | 0.07397 | +1.46% | 1.57x |
| 2 | GRASS/USD | 53.622 | 0.3557 | +1.14% | 0.13x |
| 3 | CAP/USD | 53.408 | 0.090933 | +0.57% | 20.16x |
| 4 | PUMP/USD | 49.768 | 0.003548 | +0.54% | 1.87x |
| 5 | DGAI/USD | 38.966 | 0.76089 | -0.08% | 1.01x |
| 6 | CRV/USD | 38.130 | 0.1233 | +0.28% | 5.67x |
| 7 | MON/USD | 31.319 | 0.0089 | -1.01% | 0.37x |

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

- Persisted scans: 6234; predictions: 60389; observations: 3765243.
- Matured sampled outcomes across 1/6/24/48h: 189126; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1409 (sampled only; not a success-rate estimate).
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

**Writer:** 53275410710 · **Generation:** 6234 · **Legacy run:** 53275410710
**Main quote time:** 2027-01-02T09:07:23.582396+00:00 · **Legacy report time:** 2027-01-02T09:08:05.961007+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.090933 | 71.25 | +0.57% | 20.16x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.07397 | 68.51 | +1.46% | 1.57x | STRONG 84/100 | HIGH 61/100 | Consider small entry |
| 3 | PUMP/USD ⭐ | 0.003548 | 61.16 | +0.54% | 1.87x | STRONG 86/100 | HIGH 55/100 | Consider small entry |
| 4 | CRV/USD ⭐ | 0.1233 | 54.55 | +0.28% | 5.67x | STRONG 87/100 | HIGH 66/100 | Consider small entry |
| 5 | GRASS/USD | 0.3557 | 50.64 | +1.14% | 0.13x | MODERATE 50/100 | VERY_HIGH 81/100 | Watch |
| 6 | DGAI/USD | 0.76089 | 38.67 | -0.08% | 1.01x | WEAK 19/100 | VERY_HIGH 80/100 | Do nothing |
| 7 | MON/USD | 0.0089 | 20.01 | -1.01% | 0.37x | WEAK 5/100 | EXTREME 97/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.091032 | 69.16 | +0.57% | 20.16x | 11020 | STRONG 90/100 | VERY_HIGH 72/100 | Watch |
| 2 | STRK/USD ⭐ | 0.07389 | 58.29 | +1.46% | 1.57x | 10521 | STRONG 79/100 | HIGH 61/100 | Consider small entry |
| 3 | CRV/USD ⭐ | 0.1233 | 49.53 | +0.28% | 5.67x | 3090 | STRONG 85/100 | HIGH 66/100 | Consider small entry |
| 4 | PUMP/USD ⭐ | 0.003548 | 46.58 | +0.54% | 1.87x | 8212 | STRONG 78/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** CAP/USD, STRK/USD, PUMP/USD, CRV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
