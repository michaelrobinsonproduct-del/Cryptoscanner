# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T17:03:54.729752+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51116727065
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 03a409a18f4d52cb43e2e45c90585f5f8d319061 (atomic ledger/results publication)
**Ledger generation:** 5044 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 592; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.1042 | 84.544 | 92.793 | +8.10% | +0.19% | 0.08x | 14.4 | 2026-12-22T17:03:47.615374+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | CC/USD | 0.08447 | 71.369 | 74.308 | +5.25% | -0.11% | 0.76x | 8.3 | 2026-12-22T17:03:47.615374+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 3 | TRX/USD | 0.278415 | 58.481 | 48.448 | +0.35% | -0.08% | 2.05x | 0.0 | 2026-12-22T17:03:47.615374+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 4 | CAP/USD | 0.097831 | 54.069 | 47.170 | +2.43% | +0.05% | 1.66x | 6.1 | 2026-12-22T17:03:47.615374+00:00 | Not calibrated | MODERATE 62/100 | HIGH 60/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.72731 | 53.697 | 54.927 | +3.24% | -0.07% | 0.91x | 22.2 | 2026-12-22T17:03:47.615374+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 6 | XBT/USD | 45244.7 | 53.029 | 58.830 | +0.55% | -0.16% | 0.50x | 0.0 | 2026-12-22T17:03:47.615374+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | PEARL/USD | 1.4544 | 50.186 | 53.028 | +2.49% | +0.26% | 0.58x | 0.7 | 2026-12-22T17:03:47.615374+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | DCR/USD | 7.471 | 42.606 | 43.990 | +2.34% | -0.11% | 0.92x | 6.7 | 2026-12-22T17:03:47.615374+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 9 | ATOM/USD | 0.9049 | 25.977 | 28.384 | +0.58% | -0.58% | 1.05x | 14.4 | 2026-12-22T17:03:47.615374+00:00 | Not calibrated | WEAK 18/100 | EXTREME 86/100 | Do nothing | WATCH |
| 10 | STRK/USD | 0.04942 | 25.263 | 39.992 | +1.50% | -1.77% | 0.41x | 16.2 | 2026-12-22T17:03:47.615374+00:00 | Not calibrated | WEAK 13/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 92.793 | 0.1042 | +0.19% | 0.08x |
| 2 | CC/USD | 74.308 | 0.08447 | -0.11% | 0.76x |
| 3 | XBT/USD | 58.830 | 45244.7 | -0.16% | 0.50x |
| 4 | DGAI/USD | 54.927 | 0.72731 | -0.07% | 0.91x |
| 5 | PEARL/USD | 53.028 | 1.4544 | +0.26% | 0.58x |
| 6 | TRX/USD | 48.448 | 0.278415 | -0.08% | 2.05x |
| 7 | CAP/USD | 47.170 | 0.097831 | +0.05% | 1.66x |
| 8 | DCR/USD | 43.990 | 7.471 | -0.11% | 0.92x |
| 9 | STRK/USD | 39.992 | 0.04942 | -1.77% | 0.41x |
| 10 | ATOM/USD | 28.384 | 0.9049 | -0.58% | 1.05x |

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

- Persisted scans: 5044; predictions: 49171; observations: 3046942.
- Matured sampled outcomes across 1/6/24/48h: 143745; gap abstentions: 49070. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1002 (sampled only; not a success-rate estimate).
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

**Writer:** 51116727065 · **Generation:** 5044 · **Legacy run:** 51116727065
**Main quote time:** 2026-12-22T17:03:54.729752+00:00 · **Legacy report time:** 2026-12-22T17:04:44.388118+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.1042 | 84.54 | +0.19% | 0.08x | MODERATE 57/100 | VERY_HIGH 76/100 | Watch |
| 2 | CC/USD | 0.08447 | 71.37 | -0.11% | 0.76x | WEAK 41/100 | HIGH 68/100 | Watch |
| 3 | TRX/USD | 0.278415 | 58.48 | -0.08% | 2.05x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 4 | CAP/USD ⭐ | 0.097831 | 54.07 | +0.05% | 1.66x | STRONG 72/100 | HIGH 60/100 | Watch |
| 5 | DGAI/USD | 0.72731 | 53.70 | -0.07% | 0.91x | WEAK 22/100 | VERY_HIGH 80/100 | Do nothing |
| 6 | XBT/USD | 45244.7 | 53.03 | -0.16% | 0.50x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | PEARL/USD | 1.4544 | 50.19 | +0.26% | 0.58x | MODERATE 55/100 | VERY_HIGH 75/100 | Watch |
| 8 | DCR/USD | 7.471 | 42.61 | -0.11% | 0.92x | WEAK 26/100 | VERY_HIGH 80/100 | Do nothing |
| 9 | ATOM/USD | 0.9049 | 25.98 | -0.58% | 1.05x | WEAK 18/100 | EXTREME 86/100 | Do nothing |
| 10 | STRK/USD | 0.04942 | 25.26 | -1.77% | 0.41x | WEAK 13/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.097904 | 56.84 | +0.05% | 1.66x | 5221 | MODERATE 68/100 | HIGH 66/100 | Watch |

**Same-run overlap:** CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
