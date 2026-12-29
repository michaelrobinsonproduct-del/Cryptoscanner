# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T06:42:17.040946+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52466142631
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e0abfea2d20729843583a88c5e341c2faa5cd1c2 (atomic ledger/results publication)
**Ledger generation:** 5767 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.11004 | 73.476 | 62.835 | +3.22% | -0.02% | 2.07x | 9.1 | 2026-12-29T06:42:09.571164+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.2235 | 72.324 | 58.914 | +0.78% | -0.32% | 3.74x | 3.1 | 2026-12-29T06:42:09.571164+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | HBAR/USD | 0.04626 | 67.051 | 51.727 | +1.80% | +0.06% | 7.88x | 4.3 | 2026-12-29T06:42:09.571164+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 4 | VVV/USD | 37.672 | 67.045 | 67.790 | +2.60% | +0.42% | 0.71x | 10.9 | 2026-12-29T06:42:09.571164+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | ZAMA/USD | 0.02969 | 66.386 | 47.492 | +2.59% | +0.78% | 27.22x | 3.4 | 2026-12-29T06:42:09.571164+00:00 | Not calibrated | STRONG 88/100 | HIGH 67/100 | Watch | WATCH |
| 6 | BCH/USD | 185.84 | 63.852 | 46.230 | +1.13% | +0.52% | 2.61x | 2.2 | 2026-12-29T06:42:09.571164+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 7 | TRX/USD | 0.286173 | 61.228 | 46.148 | +0.66% | +0.02% | 7.75x | 0.0 | 2026-12-29T06:42:09.571164+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 8 | PENGU/USD | 0.003227 | 61.026 | 43.847 | +1.77% | +0.44% | 3.00x | 3.1 | 2026-12-29T06:42:09.571164+00:00 | Not calibrated | STRONG 86/100 | HIGH 60/100 | Watch | WATCH |
| 9 | ZEC/USD | 824.1 | 60.376 | 59.297 | +0.87% | +0.03% | 1.09x | 3.5 | 2026-12-29T06:42:09.571164+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5611 | 56.024 | 59.150 | +0.92% | +0.30% | 0.54x | 1.8 | 2026-12-29T06:42:09.571164+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | FIGHT/USD | 0.0207 | 55.548 | 59.990 | +7.70% | +0.74% | 0.19x | 33.8 | 2026-12-29T06:42:09.571164+00:00 | Not calibrated | MODERATE 48/100 | EXTREME 87/100 | Do nothing | WATCH |
| 12 | LINK/USD | 7.67249 | 55.285 | 51.699 | +1.21% | +0.26% | 1.23x | 3.3 | 2026-12-29T06:42:09.571164+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 67.790 | 37.672 | +0.42% | 0.71x |
| 2 | ALGO/USD | 62.835 | 0.11004 | -0.02% | 2.07x |
| 3 | FIGHT/USD | 59.990 | 0.0207 | +0.74% | 0.19x |
| 4 | ZEC/USD | 59.297 | 824.1 | +0.03% | 1.09x |
| 5 | SUI/USD | 59.150 | 0.5611 | +0.30% | 0.54x |
| 6 | NEAR/USD | 58.914 | 2.2235 | -0.32% | 3.74x |
| 7 | HBAR/USD | 51.727 | 0.04626 | +0.06% | 7.88x |
| 8 | LINK/USD | 51.699 | 7.67249 | +0.26% | 1.23x |
| 9 | ZAMA/USD | 47.492 | 0.02969 | +0.78% | 27.22x |
| 10 | BCH/USD | 46.230 | 185.84 | +0.52% | 2.61x |
| 11 | TRX/USD | 46.148 | 0.286173 | +0.02% | 7.75x |
| 12 | PENGU/USD | 43.847 | 0.003227 | +0.44% | 3.00x |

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

- Persisted scans: 5767; predictions: 55313; observations: 3482655.
- Matured sampled outcomes across 1/6/24/48h: 168464; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1140 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52466142631 · **Generation:** 5767 · **Legacy run:** 52466142631
**Main quote time:** 2026-12-29T06:42:17.040946+00:00 · **Legacy report time:** 2026-12-29T06:42:43.724490+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.11004 | 73.48 | -0.02% | 2.07x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | NEAR/USD | 2.2235 | 72.32 | -0.32% | 3.74x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | HBAR/USD ⭐ | 0.04626 | 67.05 | +0.06% | 7.88x | STRONG 89/100 | HIGH 55/100 | Watch |
| 4 | VVV/USD | 37.672 | 67.05 | +0.42% | 0.71x | MODERATE 59/100 | VERY_HIGH 76/100 | Watch |
| 5 | ZAMA/USD ⭐ | 0.02969 | 66.39 | +0.78% | 27.22x | STRONG 98/100 | HIGH 67/100 | Consider small entry |
| 6 | BCH/USD | 185.84 | 63.85 | +0.52% | 2.61x | STRONG 87/100 | HIGH 55/100 | Watch |
| 7 | TRX/USD | 0.286173 | 61.23 | +0.02% | 7.75x | STRONG 76/100 | HIGH 55/100 | Watch |
| 8 | PENGU/USD | 0.003227 | 61.03 | +0.44% | 3.00x | STRONG 86/100 | HIGH 60/100 | Watch |
| 9 | ZEC/USD | 824.1 | 60.38 | +0.03% | 1.09x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 10 | SUI/USD | 0.5611 | 56.02 | +0.30% | 0.54x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 11 | FIGHT/USD | 0.0207 | 55.55 | +0.74% | 0.19x | MODERATE 48/100 | EXTREME 87/100 | Do nothing |
| 12 | LINK/USD ⭐ | 7.67249 | 55.28 | +0.26% | 1.23x | STRONG 73/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HBAR/USD ⭐ | 0.04625 | 64.69 | +0.06% | 7.88x | 5677 | STRONG 87/100 | HIGH 55/100 | Watch |
| 2 | ZAMA/USD ⭐ | 0.02969 | 63.76 | +0.78% | 27.22x | 1611 | STRONG 97/100 | HIGH 67/100 | Consider small entry |
| 3 | LINK/USD ⭐ | 7.67713 | 54.83 | +0.26% | 1.23x | 5158 | STRONG 72/100 | HIGH 62/100 | Watch |

**Same-run overlap:** HBAR/USD, ZAMA/USD, LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
