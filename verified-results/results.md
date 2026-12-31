# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T00:13:46.153717+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52867269571
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3a6a0ce575abc255552311131f7b6ddf0227c400 (atomic ledger/results publication)
**Ledger generation:** 5996 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LIGHTER/USD | 2.451 | 74.101 | 50.566 | +1.87% | +1.71% | 2.73x | 12.2 | 2026-12-31T00:13:40.227215+00:00 | Not calibrated | STRONG 87/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | UNI/USD | 4.9255 | 71.094 | 52.873 | +0.27% | +0.80% | 2.42x | 5.3 | 2026-12-31T00:13:40.227215+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XMR/USD | 398.16 | 68.037 | 49.202 | +0.42% | +0.77% | 3.47x | 5.5 | 2026-12-31T00:13:40.227215+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.5584 | 60.026 | 53.057 | +0.36% | +0.40% | 1.50x | 9.0 | 2026-12-31T00:13:40.227215+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 5 | DASH/USD | 34.532 | 48.359 | 52.219 | +0.93% | +0.16% | 0.54x | 18.5 | 2026-12-31T00:13:40.227215+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ACU/USD | 0.1057 | 17.942 | 36.000 | +0.57% | -1.96% | 0.18x | 9.5 | 2026-12-31T00:13:40.227215+00:00 | Not calibrated | WEAK 14/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 53.057 | 2.5584 | +0.40% | 1.50x |
| 2 | UNI/USD | 52.873 | 4.9255 | +0.80% | 2.42x |
| 3 | DASH/USD | 52.219 | 34.532 | +0.16% | 0.54x |
| 4 | LIGHTER/USD | 50.566 | 2.451 | +1.71% | 2.73x |
| 5 | XMR/USD | 49.202 | 398.16 | +0.77% | 3.47x |
| 6 | ACU/USD | 36.000 | 0.1057 | -1.96% | 0.18x |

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

- Persisted scans: 5996; predictions: 57972; observations: 3621108.
- Matured sampled outcomes across 1/6/24/48h: 177403; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1179 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52867269571 · **Generation:** 5996 · **Legacy run:** 52867269571
**Main quote time:** 2026-12-31T00:13:46.153717+00:00 · **Legacy report time:** 2026-12-31T00:14:39.515927+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LIGHTER/USD ⭐ | 2.451 | 74.10 | +1.71% | 2.73x | STRONG 97/100 | HIGH 61/100 | Consider small entry |
| 2 | UNI/USD ⭐ | 4.9255 | 71.09 | +0.80% | 2.42x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XMR/USD ⭐ | 398.16 | 68.04 | +0.77% | 3.47x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 4 | NEAR/USD ⭐ | 2.5584 | 60.03 | +0.40% | 1.50x | STRONG 85/100 | HIGH 55/100 | Watch |
| 5 | DASH/USD | 34.532 | 48.36 | +0.16% | 0.54x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 6 | ACU/USD | 0.1057 | 17.94 | -1.96% | 0.18x | WEAK 14/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LIGHTER/USD ⭐ | 2.467 | 72.68 | +1.71% | 2.73x | 6164 | STRONG 96/100 | HIGH 61/100 | Consider small entry |
| 2 | HYPE/USD | 66.3 | 51.81 | +0.17% | 1.75x | 14162 | MODERATE 61/100 | HIGH 55/100 | Watch |
| 3 | XMR/USD ⭐ | 398.49 | 49.80 | +0.77% | 3.47x | 7694 | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 4 | UNI/USD ⭐ | 4.9246 | 48.90 | +0.80% | 2.42x | 8913 | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 5 | NEAR/USD ⭐ | 2.5621 | 46.31 | +0.40% | 1.50x | 32291 | STRONG 78/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LIGHTER/USD, UNI/USD, XMR/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
