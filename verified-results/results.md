# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T14:15:23.799566+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48799343048
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7baeea6a657d7c39e8e47c6c59fdaa776b4e5135 (atomic ledger/results publication)
**Ledger generation:** 3800 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GRASS/USD | 0.3267 | 89.761 | 79.675 | +7.50% | +0.25% | 1.89x | 12.3 | 2026-12-11T14:15:17.446707+00:00 | Not calibrated | STRONG 85/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | LTC/USD | 37.32 | 82.477 | 78.723 | +3.58% | +0.03% | 1.36x | 2.7 | 2026-12-11T14:15:17.446707+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SENT/USD | 0.025042 | 80.086 | 71.888 | +7.89% | -0.78% | 2.21x | 8.0 | 2026-12-11T14:15:17.446707+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | DOT/USD | 0.5504 | 64.264 | 53.579 | +3.25% | +0.22% | 1.96x | 5.5 | 2026-12-11T14:15:17.446707+00:00 | Not calibrated | STRONG 77/100 | HIGH 60/100 | Watch | WATCH |
| 5 | TRUST/USD | 0.07772 | 51.018 | 53.142 | +3.86% | -1.53% | 1.55x | 24.4 | 2026-12-11T14:15:17.446707+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 6 | XLM/USD | 0.117971 | 49.994 | 51.689 | +0.58% | -0.31% | 0.98x | 4.0 | 2026-12-11T14:15:17.446707+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | UNI/USD | 3.7417 | 49.339 | 35.339 | +0.33% | -0.20% | 5.35x | 5.6 | 2026-12-11T14:15:17.446707+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.09712 | 48.931 | 53.911 | +0.58% | +0.31% | 0.35x | 10.3 | 2026-12-11T14:15:17.446707+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | GBP/USD | 1.29403 | 47.773 | 56.920 | +0.28% | -0.04% | 0.10x | 0.1 | 2026-12-11T14:15:17.446707+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | AUD/USD | 0.65245 | 40.349 | 39.565 | +0.53% | +0.00% | 1.08x | 2.1 | 2026-12-11T14:15:17.446707+00:00 | Not calibrated | MODERATE 45/100 | HIGH 62/100 | Watch | WATCH |
| 11 | QNT/USD | 115.1 | 40.299 | 38.568 | +0.49% | -0.35% | 1.35x | 6.1 | 2026-12-11T14:15:17.446707+00:00 | Not calibrated | WEAK 40/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XAUT/USD | 3697 | 40.011 | 42.081 | +1.09% | -0.07% | 0.83x | 0.3 | 2026-12-11T14:15:17.446707+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | GRASS/USD | 79.675 | 0.3267 | +0.25% | 1.89x |
| 2 | LTC/USD | 78.723 | 37.32 | +0.03% | 1.36x |
| 3 | SENT/USD | 71.888 | 0.025042 | -0.78% | 2.21x |
| 4 | GBP/USD | 56.920 | 1.29403 | -0.04% | 0.10x |
| 5 | ALGO/USD | 53.911 | 0.09712 | +0.31% | 0.35x |
| 6 | DOT/USD | 53.579 | 0.5504 | +0.22% | 1.96x |
| 7 | TRUST/USD | 53.142 | 0.07772 | -1.53% | 1.55x |
| 8 | XLM/USD | 51.689 | 0.117971 | -0.31% | 0.98x |
| 9 | XAUT/USD | 42.081 | 3697 | -0.07% | 0.83x |
| 10 | AUD/USD | 39.565 | 0.65245 | +0.00% | 1.08x |
| 11 | QNT/USD | 38.568 | 115.1 | -0.35% | 1.35x |
| 12 | UNI/USD | 35.339 | 3.7417 | -0.20% | 5.35x |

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

- Persisted scans: 3800; predictions: 35851; observations: 2300149.
- Matured sampled outcomes across 1/6/24/48h: 102571; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 703 (sampled only; not a success-rate estimate).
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

**Writer:** 48799343048 · **Generation:** 3800 · **Legacy run:** 48799343048
**Main quote time:** 2026-12-11T14:15:23.799566+00:00 · **Legacy report time:** 2026-12-11T14:16:01.437107+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD ⭐ | 0.3267 | 89.76 | +0.25% | 1.89x | STRONG 95/100 | HIGH 61/100 | Consider small entry |
| 2 | LTC/USD | 37.32 | 82.48 | +0.03% | 1.36x | STRONG 76/100 | HIGH 55/100 | Watch |
| 3 | SENT/USD | 0.025042 | 80.09 | -0.78% | 2.21x | STRONG 70/100 | VERY_HIGH 73/100 | Watch |
| 4 | DOT/USD ⭐ | 0.5504 | 64.26 | +0.22% | 1.96x | STRONG 87/100 | HIGH 60/100 | Consider small entry |
| 5 | TRUST/USD | 0.07772 | 51.02 | -1.53% | 1.55x | WEAK 36/100 | VERY_HIGH 77/100 | Do nothing |
| 6 | XLM/USD | 0.117971 | 49.99 | -0.31% | 0.98x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 7 | UNI/USD | 3.7417 | 49.34 | -0.20% | 5.35x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 8 | ALGO/USD | 0.09712 | 48.93 | +0.31% | 0.35x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 9 | GBP/USD | 1.29403 | 47.77 | -0.04% | 0.10x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | AUD/USD | 0.65245 | 40.35 | +0.00% | 1.08x | MODERATE 45/100 | HIGH 62/100 | Watch |
| 11 | QNT/USD | 115.1 | 40.30 | -0.35% | 1.35x | WEAK 40/100 | HIGH 61/100 | Watch |
| 12 | XAUT/USD | 3697 | 40.01 | -0.07% | 0.83x | WEAK 25/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD ⭐ | 0.3279 | 80.82 | +0.25% | 1.89x | 3300 | STRONG 90/100 | HIGH 61/100 | Consider small entry |
| 2 | DOT/USD ⭐ | 0.5499 | 77.83 | +0.22% | 1.96x | 11770 | STRONG 94/100 | HIGH 60/100 | Consider small entry |
| 3 | TON/USD | 0.769 | 67.94 | +0.52% | 2.27x | 2145 | STRONG 79/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** GRASS/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
