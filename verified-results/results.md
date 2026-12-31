# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T19:36:42.851738+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53025565823
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 41b96169322d66207284269e501fbb77f8ddf8db (atomic ledger/results publication)
**Ledger generation:** 6080 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 70.59 | 115.079 | 98.582 | +6.68% | +0.30% | 4.45x | 2.8 | 2026-12-31T19:36:35.919191+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 1032.96 | 106.335 | 95.328 | +6.12% | +0.32% | 1.94x | 5.0 | 2026-12-31T19:36:35.919191+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | CC/USD | 0.09995 | 89.456 | 72.843 | +2.69% | +0.32% | 8.97x | 2.0 | 2026-12-31T19:36:35.919191+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | PUMP/USD | 0.003662 | 89.093 | 82.384 | +5.17% | +1.13% | 1.10x | 10.9 | 2026-12-31T19:36:35.919191+00:00 | Not calibrated | STRONG 75/100 | HIGH 68/100 | Watch | WATCH |
| 5 | QNT/USD | 114.17 | 62.057 | 45.341 | +0.71% | +0.34% | 3.82x | 7.0 | 2026-12-31T19:36:35.919191+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 6 | PAXG/USD | 3554.74 | 49.047 | 51.235 | +1.36% | -0.01% | 0.79x | 0.5 | 2026-12-31T19:36:35.919191+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | ACU/USD | 0.1096 | 47.067 | 59.120 | +4.28% | -0.91% | 0.25x | 9.1 | 2026-12-31T19:36:35.919191+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 8 | ATOM/USD | 0.9531 | 46.930 | 54.735 | +4.07% | +0.08% | 0.18x | 12.6 | 2026-12-31T19:36:35.919191+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | STRK/USD | 0.07411 | 43.601 | 55.898 | +0.71% | -1.23% | 0.38x | 8.1 | 2026-12-31T19:36:35.919191+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 98.582 | 70.59 | +0.30% | 4.45x |
| 2 | ZEC/USD | 95.328 | 1032.96 | +0.32% | 1.94x |
| 3 | PUMP/USD | 82.384 | 0.003662 | +1.13% | 1.10x |
| 4 | CC/USD | 72.843 | 0.09995 | +0.32% | 8.97x |
| 5 | ACU/USD | 59.120 | 0.1096 | -0.91% | 0.25x |
| 6 | STRK/USD | 55.898 | 0.07411 | -1.23% | 0.38x |
| 7 | ATOM/USD | 54.735 | 0.9531 | +0.08% | 0.18x |
| 8 | PAXG/USD | 51.235 | 3554.74 | -0.01% | 0.79x |
| 9 | QNT/USD | 45.341 | 114.17 | +0.34% | 3.82x |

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

- Persisted scans: 6080; predictions: 58958; observations: 3671946.
- Matured sampled outcomes across 1/6/24/48h: 181957; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1299 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53025565823 · **Generation:** 6080 · **Legacy run:** 53025565823
**Main quote time:** 2026-12-31T19:36:42.851738+00:00 · **Legacy report time:** 2026-12-31T19:37:34.754997+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 70.59 | 115.08 | +0.30% | 4.45x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 1032.96 | 106.33 | +0.32% | 1.94x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | CC/USD ⭐ | 0.09995 | 89.46 | +0.32% | 8.97x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | PUMP/USD ⭐ | 0.003662 | 89.09 | +1.13% | 1.10x | STRONG 85/100 | HIGH 68/100 | Watch |
| 5 | QNT/USD | 114.17 | 62.06 | +0.34% | 3.82x | STRONG 86/100 | HIGH 55/100 | Watch |
| 6 | PAXG/USD | 3554.74 | 49.05 | -0.01% | 0.79x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 7 | ACU/USD | 0.1096 | 47.07 | -0.91% | 0.25x | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing |
| 8 | ATOM/USD | 0.9531 | 46.93 | +0.08% | 0.18x | WEAK 38/100 | VERY_HIGH 81/100 | Watch |
| 9 | STRK/USD | 0.07411 | 43.60 | -1.23% | 0.38x | WEAK 27/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 70.58 | 100.00 | +0.30% | 4.45x | 18663 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 1032.8 | 95.62 | +0.32% | 1.94x | 52778 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PUMP/USD ⭐ | 0.003654 | 86.79 | +1.13% | 1.10x | 7987 | STRONG 83/100 | HIGH 68/100 | Watch |
| 4 | CC/USD ⭐ | 0.09989 | 84.52 | +0.32% | 8.97x | 21081 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** HYPE/USD, ZEC/USD, CC/USD, PUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
