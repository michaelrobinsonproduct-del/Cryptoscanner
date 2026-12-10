# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T19:31:06.948030+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48627762170
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a77c65bb1aad3f3fc3d46d2df46b738f2d97d468 (atomic ledger/results publication)
**Ledger generation:** 3712 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 592; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09896 | 103.444 | 76.432 | +5.20% | +2.40% | 4.78x | 15.2 | 2026-12-10T19:30:58.153186+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | CAP/USD | 0.099293 | 91.416 | 76.597 | +6.61% | -0.04% | 2.89x | 20.8 | 2026-12-10T19:30:58.153186+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | GRASS/USD | 0.3035 | 86.586 | 71.852 | +7.17% | +0.70% | 2.12x | 16.4 | 2026-12-10T19:30:58.153186+00:00 | Not calibrated | STRONG 93/100 | HIGH 66/100 | Consider small entry | WATCH |
| 4 | JTO/USD | 0.16005 | 73.167 | 54.408 | +4.20% | +0.79% | 2.48x | 11.9 | 2026-12-10T19:30:58.153186+00:00 | Not calibrated | STRONG 87/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | STRK/USD | 0.04406 | 46.507 | 51.600 | +2.27% | +0.34% | 0.32x | 13.6 | 2026-12-10T19:30:58.153186+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | FET/USD | 0.0892 | 45.760 | 49.633 | +2.65% | +0.11% | 0.56x | 22.5 | 2026-12-10T19:30:58.153186+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 7 | XPL/USD | 0.02528 | 43.676 | 46.680 | +2.89% | -0.04% | 0.72x | 15.8 | 2026-12-10T19:30:58.153186+00:00 | Not calibrated | WEAK 22/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | AAVE/USD | 93.14 | 43.338 | 44.144 | +0.52% | +0.29% | 0.77x | 5.4 | 2026-12-10T19:30:58.153186+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 9 | DGAI/USD | 0.76919 | 36.270 | 34.281 | +0.61% | +0.26% | 1.07x | 28.4 | 2026-12-10T19:30:58.153186+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | MORPHO/USD | 1.2943 | 28.881 | 33.322 | +0.91% | -1.32% | 1.22x | 9.0 | 2026-12-10T19:30:58.153186+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 84/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 76.597 | 0.099293 | -0.04% | 2.89x |
| 2 | ALGO/USD | 76.432 | 0.09896 | +2.40% | 4.78x |
| 3 | GRASS/USD | 71.852 | 0.3035 | +0.70% | 2.12x |
| 4 | JTO/USD | 54.408 | 0.16005 | +0.79% | 2.48x |
| 5 | STRK/USD | 51.600 | 0.04406 | +0.34% | 0.32x |
| 6 | FET/USD | 49.633 | 0.0892 | +0.11% | 0.56x |
| 7 | XPL/USD | 46.680 | 0.02528 | -0.04% | 0.72x |
| 8 | AAVE/USD | 44.144 | 93.14 | +0.29% | 0.77x |
| 9 | DGAI/USD | 34.281 | 0.76919 | +0.26% | 1.07x |
| 10 | MORPHO/USD | 33.322 | 1.2943 | -1.32% | 1.22x |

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

- Persisted scans: 3712; predictions: 34925; observations: 2247765.
- Matured sampled outcomes across 1/6/24/48h: 98578; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 652 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48627762170 · **Generation:** 3712 · **Legacy run:** 48627762170
**Main quote time:** 2026-12-10T19:31:06.948030+00:00 · **Legacy report time:** 2026-12-10T19:31:54.759440+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09896 | 103.44 | +2.40% | 4.78x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | CAP/USD | 0.099293 | 91.42 | -0.04% | 2.89x | MODERATE 66/100 | VERY_HIGH 73/100 | Watch |
| 3 | GRASS/USD ⭐ | 0.3035 | 86.59 | +0.70% | 2.12x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 4 | JTO/USD ⭐ | 0.16005 | 73.17 | +0.79% | 2.48x | STRONG 97/100 | VERY_HIGH 73/100 | Watch |
| 5 | STRK/USD | 0.04406 | 46.51 | +0.34% | 0.32x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 6 | FET/USD | 0.0892 | 45.76 | +0.11% | 0.56x | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing |
| 7 | XPL/USD | 0.02528 | 43.68 | -0.04% | 0.72x | WEAK 22/100 | EXTREME 87/100 | Do nothing |
| 8 | AAVE/USD | 93.14 | 43.34 | +0.29% | 0.77x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 9 | DGAI/USD ⭐ | 0.76919 | 36.27 | +0.26% | 1.07x | MODERATE 53/100 | VERY_HIGH 74/100 | Watch |
| 10 | MORPHO/USD | 1.2943 | 28.88 | -1.32% | 1.22x | WEAK 24/100 | VERY_HIGH 84/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.0991 | 95.80 | +2.40% | 4.78x | 8882 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | JTO/USD ⭐ | 0.16006 | 73.82 | +0.79% | 2.48x | 2034 | STRONG 97/100 | VERY_HIGH 73/100 | Watch |
| 3 | GRASS/USD ⭐ | 0.3052 | 72.78 | +0.70% | 2.12x | 1815 | STRONG 96/100 | HIGH 66/100 | Consider small entry |
| 4 | DGAI/USD ⭐ | 0.76928 | 39.02 | +0.26% | 1.07x | 38721 | MODERATE 55/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** ALGO/USD, GRASS/USD, JTO/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
