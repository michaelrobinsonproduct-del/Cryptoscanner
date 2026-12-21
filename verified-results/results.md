# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T18:42:22.998625+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50871599189
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 73a71697c75404622acc5d9c16ec71651d5a35fc (atomic ledger/results publication)
**Ledger generation:** 4911 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FUN/USD | 0.0086 | 61.235 | 70.043 | +7.23% | -0.47% | 0.35x | 11.6 | 2026-12-21T18:42:18.377513+00:00 | Not calibrated | WEAK 31/100 | EXTREME 94/100 | Do nothing | WATCH |
| 2 | GEN/USD | 0.02762 | 61.020 | 65.796 | +8.65% | +0.25% | 0.40x | 25.3 | 2026-12-21T18:42:18.377513+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 87/100 | Do nothing | WATCH |
| 3 | CC/USD | 0.07659 | 51.810 | 34.125 | +0.63% | +0.54% | 2.78x | 5.2 | 2026-12-21T18:42:18.377513+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 4 | SKY/USD | 0.04624 | 49.424 | 51.138 | +3.72% | +0.00% | 0.83x | 15.2 | 2026-12-21T18:42:18.377513+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | ENSO/USD | 0.3221 | 46.705 | 52.493 | +3.27% | +0.03% | 0.41x | 3.1 | 2026-12-21T18:42:18.377513+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | AUD/USD | 0.64865 | 34.607 | 41.892 | +0.35% | +0.02% | 0.26x | 1.4 | 2026-12-21T18:42:18.377513+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | CAP/USD | 0.093108 | 32.609 | 38.335 | +1.49% | -0.58% | 0.72x | 6.1 | 2026-12-21T18:42:18.377513+00:00 | Not calibrated | WEAK 21/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FUN/USD | 70.043 | 0.0086 | -0.47% | 0.35x |
| 2 | GEN/USD | 65.796 | 0.02762 | +0.25% | 0.40x |
| 3 | ENSO/USD | 52.493 | 0.3221 | +0.03% | 0.41x |
| 4 | SKY/USD | 51.138 | 0.04624 | +0.00% | 0.83x |
| 5 | AUD/USD | 41.892 | 0.64865 | +0.02% | 0.26x |
| 6 | CAP/USD | 38.335 | 0.093108 | -0.58% | 0.72x |
| 7 | CC/USD | 34.125 | 0.07659 | +0.54% | 2.78x |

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

- Persisted scans: 4911; predictions: 47983; observations: 2967364.
- Matured sampled outcomes across 1/6/24/48h: 141299; gap abstentions: 47955. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50871599189 · **Generation:** 4911 · **Legacy run:** 50871599189
**Main quote time:** 2026-12-21T18:42:22.998625+00:00 · **Legacy report time:** 2026-12-21T18:42:59.868960+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD | 0.0086 | 61.24 | -0.47% | 0.35x | WEAK 31/100 | EXTREME 94/100 | Do nothing |
| 2 | GEN/USD | 0.02762 | 61.02 | +0.25% | 0.40x | MODERATE 51/100 | EXTREME 87/100 | Do nothing |
| 3 | CC/USD ⭐ | 0.07659 | 51.81 | +0.54% | 2.78x | STRONG 91/100 | HIGH 60/100 | Consider small entry |
| 4 | SKY/USD | 0.04624 | 49.42 | +0.00% | 0.83x | WEAK 40/100 | VERY_HIGH 73/100 | Watch |
| 5 | ENSO/USD | 0.3221 | 46.70 | +0.03% | 0.41x | WEAK 43/100 | VERY_HIGH 82/100 | Watch |
| 6 | AUD/USD | 0.64865 | 34.61 | +0.02% | 0.26x | WEAK 37/100 | VERY_HIGH 70/100 | Watch |
| 7 | CAP/USD | 0.093108 | 32.61 | -0.58% | 0.72x | WEAK 21/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.07659 | 41.67 | +0.54% | 2.78x | 2645 | STRONG 86/100 | HIGH 60/100 | Consider small entry |
| 2 | BILL/USD | 0.003483 | 27.39 | +0.35% | 2.46x | 1895 | MODERATE 64/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
