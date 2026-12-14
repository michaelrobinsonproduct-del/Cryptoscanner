# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T18:12:48.027915+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49356670832
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 48dde733347b2afdb2bddb0d46363b9c7be13e9b (atomic ledger/results publication)
**Ledger generation:** 4142 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.04234 | 88.884 | 65.162 | +10.23% | +1.74% | 4.02x | 37.9 | 2026-12-14T18:12:41.817618+00:00 | Not calibrated | STRONG 84/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | SAPIEN/USD | 0.03953 | 77.719 | 74.525 | +9.90% | +0.18% | 1.23x | 5.1 | 2026-12-14T18:12:41.817618+00:00 | Not calibrated | MODERATE 64/100 | HIGH 67/100 | Watch | WATCH |
| 3 | HYPE/USD | 62.11 | 75.750 | 61.713 | +1.07% | -0.19% | 3.16x | 1.6 | 2026-12-14T18:12:41.817618+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | MON/USD | 0.00747 | 73.932 | 79.090 | +10.50% | -0.40% | 0.68x | 13.4 | 2026-12-14T18:12:41.817618+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | ARB/USD | 0.1004 | 56.717 | 42.214 | +1.72% | -0.10% | 7.33x | 9.9 | 2026-12-14T18:12:41.817618+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.7679 | 55.188 | 58.128 | +4.80% | +0.09% | 0.66x | 18.2 | 2026-12-14T18:12:41.817618+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1017 | 54.588 | 38.106 | +0.99% | +0.30% | 2.87x | 19.7 | 2026-12-14T18:12:41.817618+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 8 | TAO/USD | 149.574 | 50.228 | 57.760 | +0.88% | -1.12% | 0.81x | 6.8 | 2026-12-14T18:12:41.817618+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 9 | PUMP/USD | 0.002429 | 38.173 | 37.168 | +0.50% | -0.25% | 1.22x | 4.1 | 2026-12-14T18:12:41.817618+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.277954 | 33.364 | 41.776 | +0.64% | +0.05% | 0.13x | 0.3 | 2026-12-14T18:12:41.817618+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 79.090 | 0.00747 | -0.40% | 0.68x |
| 2 | SAPIEN/USD | 74.525 | 0.03953 | +0.18% | 1.23x |
| 3 | STRK/USD | 65.162 | 0.04234 | +1.74% | 4.02x |
| 4 | HYPE/USD | 61.713 | 62.11 | -0.19% | 3.16x |
| 5 | TRUMP/USD | 58.128 | 0.7679 | +0.09% | 0.66x |
| 6 | TAO/USD | 57.760 | 149.574 | -1.12% | 0.81x |
| 7 | ARB/USD | 42.214 | 0.1004 | -0.10% | 7.33x |
| 8 | TRX/USD | 41.776 | 0.277954 | +0.05% | 0.13x |
| 9 | ENA/USD | 38.106 | 0.1017 | +0.30% | 2.87x |
| 10 | PUMP/USD | 37.168 | 0.002429 | -0.25% | 1.22x |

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

- Persisted scans: 4142; predictions: 39874; observations: 2505839.
- Matured sampled outcomes across 1/6/24/48h: 118400; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49356670832 · **Generation:** 4142 · **Legacy run:** 49356670832
**Main quote time:** 2026-12-14T18:12:48.027915+00:00 · **Legacy report time:** 2026-12-14T18:13:15.345783+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04234 | 88.88 | +1.74% | 4.02x | STRONG 94/100 | HIGH 67/100 | Consider small entry |
| 2 | SAPIEN/USD ⭐ | 0.03953 | 77.72 | +0.18% | 1.23x | STRONG 74/100 | HIGH 67/100 | Watch |
| 3 | HYPE/USD | 62.11 | 75.75 | -0.19% | 3.16x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | MON/USD | 0.00747 | 73.93 | -0.40% | 0.68x | WEAK 37/100 | VERY_HIGH 82/100 | Watch |
| 5 | ARB/USD | 0.1004 | 56.72 | -0.10% | 7.33x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 6 | TRUMP/USD | 0.7679 | 55.19 | +0.09% | 0.66x | WEAK 43/100 | VERY_HIGH 81/100 | Watch |
| 7 | ENA/USD | 0.1017 | 54.59 | +0.30% | 2.87x | STRONG 77/100 | HIGH 61/100 | Watch |
| 8 | TAO/USD | 149.574 | 50.23 | -1.12% | 0.81x | WEAK 30/100 | VERY_HIGH 72/100 | Do nothing |
| 9 | PUMP/USD | 0.002429 | 38.17 | -0.25% | 1.22x | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing |
| 10 | TRX/USD | 0.277954 | 33.36 | +0.05% | 0.13x | WEAK 37/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.0426 | 88.73 | +1.74% | 4.02x | 4300 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | SAPIEN/USD ⭐ | 0.03948 | 72.69 | +0.18% | 1.23x | 4553 | MODERATE 66/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** STRK/USD, SAPIEN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
