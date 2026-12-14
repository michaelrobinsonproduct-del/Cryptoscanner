# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T22:07:11.325175+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49404344279
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f99357ccd941d8ab5f5b01f83dc74a6cc0e31fd5 (atomic ledger/results publication)
**Ledger generation:** 4165 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FIGHT/USD | 0.04036 | 72.485 | 71.442 | +6.72% | +0.57% | 0.82x | 14.9 | 2026-12-14T22:07:05.331532+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | STRK/USD | 0.04058 | 70.667 | 74.582 | +5.65% | -1.14% | 1.18x | 14.8 | 2026-12-14T22:07:05.331532+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 3 | LTC/USD | 40.17 | 70.507 | 55.133 | +0.37% | +0.07% | 3.50x | 5.0 | 2026-12-14T22:07:05.331532+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 4 | MON/USD | 0.00732 | 68.045 | 78.921 | +8.28% | -0.68% | 0.25x | 13.7 | 2026-12-14T22:07:05.331532+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 5 | TRX/USD | 0.278029 | 52.959 | 41.892 | +0.66% | +0.05% | 2.08x | 1.0 | 2026-12-14T22:07:05.331532+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 6 | HYPE/USD | 61.61 | 46.041 | 55.200 | +0.26% | -0.27% | 0.22x | 3.2 | 2026-12-14T22:07:05.331532+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | CC/USD | 0.07087 | 43.350 | 39.910 | +1.06% | -0.67% | 1.68x | 5.6 | 2026-12-14T22:07:05.331532+00:00 | Not calibrated | WEAK 42/100 | HIGH 66/100 | Watch | WATCH |
| 8 | CAP/USD | 0.128681 | 30.905 | 37.464 | +0.49% | -0.46% | 0.57x | 6.1 | 2026-12-14T22:07:05.331532+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 78.921 | 0.00732 | -0.68% | 0.25x |
| 2 | STRK/USD | 74.582 | 0.04058 | -1.14% | 1.18x |
| 3 | FIGHT/USD | 71.442 | 0.04036 | +0.57% | 0.82x |
| 4 | HYPE/USD | 55.200 | 61.61 | -0.27% | 0.22x |
| 5 | LTC/USD | 55.133 | 40.17 | +0.07% | 3.50x |
| 6 | TRX/USD | 41.892 | 0.278029 | +0.05% | 2.08x |
| 7 | CC/USD | 39.910 | 0.07087 | -0.67% | 1.68x |
| 8 | CAP/USD | 37.464 | 0.128681 | -0.46% | 0.57x |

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

- Persisted scans: 4165; predictions: 40071; observations: 2519676.
- Matured sampled outcomes across 1/6/24/48h: 119320; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49404344279 · **Generation:** 4165 · **Legacy run:** 49404344279
**Main quote time:** 2026-12-14T22:07:11.325175+00:00 · **Legacy report time:** 2026-12-14T22:07:31.245755+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD | 0.04036 | 72.48 | +0.57% | 0.82x | MODERATE 61/100 | VERY_HIGH 73/100 | Watch |
| 2 | STRK/USD | 0.04058 | 70.67 | -1.14% | 1.18x | WEAK 40/100 | VERY_HIGH 78/100 | Watch |
| 3 | LTC/USD ⭐ | 40.17 | 70.51 | +0.07% | 3.50x | STRONG 90/100 | HIGH 55/100 | Watch |
| 4 | MON/USD | 0.00732 | 68.04 | -0.68% | 0.25x | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing |
| 5 | TRX/USD | 0.278029 | 52.96 | +0.05% | 2.08x | STRONG 71/100 | HIGH 55/100 | Watch |
| 6 | HYPE/USD | 61.61 | 46.04 | -0.27% | 0.22x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | CC/USD | 0.07087 | 43.35 | -0.67% | 1.68x | WEAK 42/100 | HIGH 66/100 | Watch |
| 8 | CAP/USD | 0.128681 | 30.91 | -0.46% | 0.57x | WEAK 20/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 40.17 | 54.76 | +0.07% | 3.50x | 14806 | STRONG 82/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
