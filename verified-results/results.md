# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T03:10:31.357489+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48703048617
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f3f20d9f7055d38fbd59e9e9ac94ab32f531d761 (atomic ledger/results publication)
**Ledger generation:** 3751 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 595; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 347.79 | 67.672 | 55.019 | +1.26% | -0.47% | 2.83x | 9.8 | 2026-12-11T03:10:26.403449+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 2 | LTC/USD | 36.22 | 50.168 | 55.931 | +0.53% | +0.00% | 0.42x | 5.5 | 2026-12-11T03:10:26.403449+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | STRK/USD | 0.04358 | 49.974 | 57.443 | +3.42% | +0.02% | 0.24x | 16.1 | 2026-12-11T03:10:26.403449+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ZRO/USD | 0.661 | 47.880 | 26.754 | +1.07% | +1.23% | 4.01x | 30.3 | 2026-12-11T03:10:26.403449+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.09683 | 45.925 | 52.307 | +0.28% | -0.78% | 0.75x | 9.3 | 2026-12-11T03:10:26.403449+00:00 | Not calibrated | WEAK 28/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | FET/USD | 0.0876 | 45.703 | 45.419 | +1.51% | -0.23% | 1.14x | 11.4 | 2026-12-11T03:10:26.403449+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 7 | XDC/USD | 0.02388 | 44.153 | 27.683 | +0.55% | +0.29% | 10.90x | 16.8 | 2026-12-11T03:10:26.403449+00:00 | Not calibrated | STRONG 72/100 | HIGH 66/100 | Watch | WATCH |
| 8 | CAP/USD | 0.100982 | 29.517 | 29.075 | +0.67% | +0.77% | 0.66x | 29.8 | 2026-12-11T03:10:26.403449+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 57.443 | 0.04358 | +0.02% | 0.24x |
| 2 | LTC/USD | 55.931 | 36.22 | +0.00% | 0.42x |
| 3 | XMR/USD | 55.019 | 347.79 | -0.47% | 2.83x |
| 4 | ALGO/USD | 52.307 | 0.09683 | -0.78% | 0.75x |
| 5 | FET/USD | 45.419 | 0.0876 | -0.23% | 1.14x |
| 6 | CAP/USD | 29.075 | 0.100982 | +0.77% | 0.66x |
| 7 | XDC/USD | 27.683 | 0.02388 | +0.29% | 10.90x |
| 8 | ZRO/USD | 26.754 | 0.661 | +1.23% | 4.01x |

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

- Persisted scans: 3751; predictions: 35268; observations: 2270954.
- Matured sampled outcomes across 1/6/24/48h: 100278; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 665 (sampled only; not a success-rate estimate).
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

**Writer:** 48703048617 · **Generation:** 3751 · **Legacy run:** 48703048617
**Main quote time:** 2026-12-11T03:10:31.357489+00:00 · **Legacy report time:** 2026-12-11T03:11:18.076050+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 347.79 | 67.67 | -0.47% | 2.83x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 2 | LTC/USD | 36.22 | 50.17 | +0.00% | 0.42x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 3 | STRK/USD | 0.04358 | 49.97 | +0.02% | 0.24x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 4 | ZRO/USD | 0.661 | 47.88 | +1.23% | 4.01x | MODERATE 69/100 | VERY_HIGH 72/100 | Watch |
| 5 | ALGO/USD | 0.09683 | 45.93 | -0.78% | 0.75x | WEAK 28/100 | HIGH 68/100 | Do nothing |
| 6 | FET/USD | 0.0876 | 45.70 | -0.23% | 1.14x | WEAK 28/100 | VERY_HIGH 74/100 | Do nothing |
| 7 | XDC/USD ⭐ | 0.02388 | 44.15 | +0.29% | 10.90x | STRONG 82/100 | HIGH 66/100 | Consider small entry |
| 8 | CAP/USD | 0.100982 | 29.52 | +0.77% | 0.66x | WEAK 35/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD ⭐ | 0.02388 | 38.79 | +0.29% | 10.90x | 2976 | STRONG 79/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** XDC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
