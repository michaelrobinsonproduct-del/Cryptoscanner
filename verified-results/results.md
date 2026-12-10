# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T18:10:05.245747+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48611845176
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b511b6b0deed87b89b68f51cc605fde404a1852c (atomic ledger/results publication)
**Ledger generation:** 3704 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 589; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | APE/USD | 0.05197 | 85.465 | 68.245 | +6.85% | +0.44% | 4.97x | 19.3 | 2026-12-10T18:09:58.360474+00:00 | Not calibrated | STRONG 93/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | STRK/USD | 0.04531 | 83.204 | 74.929 | +5.18% | -0.80% | 2.23x | 8.8 | 2026-12-10T18:09:58.360474+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 3 | CAP/USD | 0.099194 | 80.832 | 87.130 | +6.51% | -0.02% | 0.38x | 2.6 | 2026-12-10T18:09:58.360474+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | GRASS/USD | 0.299 | 75.001 | 67.204 | +5.58% | +0.03% | 1.76x | 13.4 | 2026-12-10T18:09:58.360474+00:00 | Not calibrated | MODERATE 68/100 | HIGH 66/100 | Watch | WATCH |
| 5 | PIEVERSE/USD | 4.428 | 62.922 | 38.266 | +2.19% | +1.93% | 12.51x | 19.3 | 2026-12-10T18:09:58.360474+00:00 | Not calibrated | STRONG 81/100 | HIGH 66/100 | Watch | WATCH |
| 6 | XPL/USD | 0.02492 | 62.638 | 39.154 | +1.42% | +2.34% | 2.18x | 8.0 | 2026-12-10T18:09:58.360474+00:00 | Not calibrated | STRONG 86/100 | HIGH 60/100 | Watch | WATCH |
| 7 | XTEN/USD | 0.1595 | 56.539 | 61.170 | +11.30% | +0.19% | 0.44x | 31.4 | 2026-12-10T18:09:58.360474+00:00 | Not calibrated | WEAK 38/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | ALGO/USD | 0.09644 | 54.529 | 58.013 | +2.52% | -0.28% | 0.79x | 14.5 | 2026-12-10T18:09:58.360474+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 9 | JTO/USD | 0.16008 | 52.878 | 55.779 | +4.22% | -0.57% | 1.00x | 9.4 | 2026-12-10T18:09:58.360474+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 10 | FIGHT/USD | 0.03072 | 50.587 | 58.724 | +10.98% | -0.42% | 0.40x | 39.0 | 2026-12-10T18:09:58.360474+00:00 | Not calibrated | WEAK 15/100 | EXTREME 93/100 | Do nothing | WATCH |
| 11 | FET/USD | 0.0898 | 46.995 | 55.456 | +3.34% | -0.22% | 0.27x | 22.3 | 2026-12-10T18:09:58.360474+00:00 | Not calibrated | WEAK 18/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | DOT/USD | 0.5402 | 45.471 | 38.303 | +0.32% | +0.04% | 1.70x | 5.6 | 2026-12-10T18:09:58.360474+00:00 | Not calibrated | MODERATE 58/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 87.130 | 0.099194 | -0.02% | 0.38x |
| 2 | STRK/USD | 74.929 | 0.04531 | -0.80% | 2.23x |
| 3 | APE/USD | 68.245 | 0.05197 | +0.44% | 4.97x |
| 4 | GRASS/USD | 67.204 | 0.299 | +0.03% | 1.76x |
| 5 | XTEN/USD | 61.170 | 0.1595 | +0.19% | 0.44x |
| 6 | FIGHT/USD | 58.724 | 0.03072 | -0.42% | 0.40x |
| 7 | ALGO/USD | 58.013 | 0.09644 | -0.28% | 0.79x |
| 8 | JTO/USD | 55.779 | 0.16008 | -0.57% | 1.00x |
| 9 | FET/USD | 55.456 | 0.0898 | -0.22% | 0.27x |
| 10 | XPL/USD | 39.154 | 0.02492 | +2.34% | 2.18x |
| 11 | DOT/USD | 38.303 | 0.5402 | +0.04% | 1.70x |
| 12 | PIEVERSE/USD | 38.266 | 4.428 | +1.93% | 12.51x |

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

- Persisted scans: 3704; predictions: 34833; observations: 2243044.
- Matured sampled outcomes across 1/6/24/48h: 98260; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 649 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48611845176 · **Generation:** 3704 · **Legacy run:** 48611845176
**Main quote time:** 2026-12-10T18:10:05.245747+00:00 · **Legacy report time:** 2026-12-10T18:10:51.548584+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD | 0.05197 | 85.47 | +0.44% | 4.97x | STRONG 93/100 | HIGH 66/100 | Consider small entry |
| 2 | STRK/USD | 0.04531 | 83.20 | -0.80% | 2.23x | STRONG 72/100 | HIGH 61/100 | Watch |
| 3 | CAP/USD | 0.099194 | 80.83 | -0.02% | 0.38x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 4 | GRASS/USD ⭐ | 0.299 | 75.00 | +0.03% | 1.76x | STRONG 78/100 | HIGH 66/100 | Watch |
| 5 | PIEVERSE/USD | 4.428 | 62.92 | +1.93% | 12.51x | STRONG 81/100 | HIGH 66/100 | Watch |
| 6 | XPL/USD ⭐ | 0.02492 | 62.64 | +2.34% | 2.18x | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 7 | XTEN/USD | 0.1595 | 56.54 | +0.19% | 0.44x | WEAK 38/100 | EXTREME 87/100 | Do nothing |
| 8 | ALGO/USD | 0.09644 | 54.53 | -0.28% | 0.79x | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing |
| 9 | JTO/USD | 0.16008 | 52.88 | -0.57% | 1.00x | WEAK 31/100 | VERY_HIGH 80/100 | Do nothing |
| 10 | FIGHT/USD | 0.03072 | 50.59 | -0.42% | 0.40x | WEAK 15/100 | EXTREME 93/100 | Do nothing |
| 11 | FET/USD | 0.0898 | 46.99 | -0.22% | 0.27x | WEAK 18/100 | EXTREME 88/100 | Do nothing |
| 12 | DOT/USD | 0.5402 | 45.47 | +0.04% | 1.70x | MODERATE 58/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD ⭐ | 0.299 | 74.90 | +1.63% | 2.18x | 1722 | STRONG 97/100 | HIGH 66/100 | Consider small entry |
| 2 | XPL/USD ⭐ | 0.02509 | 61.07 | +2.34% | 2.18x | 4700 | STRONG 91/100 | HIGH 66/100 | Consider small entry |
| 3 | DGAI/USD | 0.77658 | 49.84 | +0.09% | 1.03x | 38829 | WEAK 35/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** GRASS/USD, XPL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
