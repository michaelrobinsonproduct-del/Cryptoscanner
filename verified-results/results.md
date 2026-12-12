# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T14:25:45.886095+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48984731490
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1c62ecb91442a952002061386f8058c08958cdde (atomic ledger/results publication)
**Ledger generation:** 3908 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 741.41 | 92.440 | 77.001 | +3.41% | +0.09% | 4.00x | 3.8 | 2026-12-12T14:25:36.899135+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 2 | LTC/USD | 39.49 | 85.810 | 67.494 | +2.15% | +0.66% | 4.89x | 5.1 | 2026-12-12T14:25:36.899135+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | FLR/USD | 0.004327 | 80.753 | 68.274 | +7.82% | -0.50% | 3.71x | 16.2 | 2026-12-12T14:25:36.899135+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | SOL/USD | 58.19 | 76.980 | 65.137 | +1.57% | +0.19% | 2.09x | 1.7 | 2026-12-12T14:25:36.899135+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5858 | 72.873 | 55.302 | +1.49% | +0.51% | 13.33x | 3.4 | 2026-12-12T14:25:36.899135+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XBT/USD | 48109 | 71.194 | 72.534 | +2.51% | +0.41% | 0.66x | 0.0 | 2026-12-12T14:25:36.899135+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.80794 | 70.217 | 65.793 | +5.20% | +0.94% | 0.97x | 29.8 | 2026-12-12T14:25:36.899135+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | XRP/USD | 0.78544 | 66.062 | 64.882 | +1.47% | +0.15% | 1.04x | 0.8 | 2026-12-12T14:25:36.899135+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ETH/USD | 1472.99 | 61.700 | 66.654 | +1.67% | +0.19% | 0.41x | 0.1 | 2026-12-12T14:25:36.899135+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XDG/USD | 0.047983 | 61.638 | 48.319 | +1.49% | +0.25% | 2.21x | 0.4 | 2026-12-12T14:25:36.899135+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 11 | PONS/USD | 0.1334 | 58.975 | 68.734 | +11.63% | -1.62% | 0.84x | 15.0 | 2026-12-12T14:25:36.899135+00:00 | Not calibrated | WEAK 29/100 | EXTREME 90/100 | Do nothing | WATCH |
| 12 | UNI/USD | 3.795 | 57.168 | 40.556 | +0.62% | +0.32% | 2.79x | 3.2 | 2026-12-12T14:25:36.899135+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 77.001 | 741.41 | +0.09% | 4.00x |
| 2 | XBT/USD | 72.534 | 48109 | +0.41% | 0.66x |
| 3 | PONS/USD | 68.734 | 0.1334 | -1.62% | 0.84x |
| 4 | FLR/USD | 68.274 | 0.004327 | -0.50% | 3.71x |
| 5 | LTC/USD | 67.494 | 39.49 | +0.66% | 4.89x |
| 6 | ETH/USD | 66.654 | 1472.99 | +0.19% | 0.41x |
| 7 | DGAI/USD | 65.793 | 0.80794 | +0.94% | 0.97x |
| 8 | SOL/USD | 65.137 | 58.19 | +0.19% | 2.09x |
| 9 | XRP/USD | 64.882 | 0.78544 | +0.15% | 1.04x |
| 10 | SUI/USD | 55.302 | 0.5858 | +0.51% | 13.33x |
| 11 | XDG/USD | 48.319 | 0.047983 | +0.25% | 2.21x |
| 12 | UNI/USD | 40.556 | 3.795 | +0.32% | 2.79x |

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

- Persisted scans: 3908; predictions: 37133; observations: 2364993.
- Matured sampled outcomes across 1/6/24/48h: 107634; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 831 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48984731490 · **Generation:** 3908 · **Legacy run:** 48984731490
**Main quote time:** 2026-12-12T14:25:45.886095+00:00 · **Legacy report time:** 2026-12-12T14:26:28.514184+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 741.41 | 92.44 | +0.09% | 4.00x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | LTC/USD ⭐ | 39.49 | 85.81 | +0.66% | 4.89x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | FLR/USD | 0.004327 | 80.75 | -0.50% | 3.71x | MODERATE 65/100 | VERY_HIGH 79/100 | Watch |
| 4 | SOL/USD ⭐ | 58.19 | 76.98 | +0.19% | 2.09x | STRONG 93/100 | HIGH 55/100 | Watch |
| 5 | SUI/USD ⭐ | 0.5858 | 72.87 | +0.51% | 13.33x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XBT/USD | 48109 | 71.19 | +0.41% | 0.66x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 7 | DGAI/USD | 0.80794 | 70.22 | +0.94% | 0.97x | MODERATE 55/100 | VERY_HIGH 74/100 | Watch |
| 8 | XRP/USD ⭐ | 0.78544 | 66.06 | +0.15% | 1.04x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 9 | ETH/USD | 1472.99 | 61.70 | +0.19% | 0.41x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 10 | XDG/USD ⭐ | 0.047983 | 61.64 | +0.25% | 2.21x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 11 | PONS/USD | 0.1334 | 58.98 | -1.62% | 0.84x | WEAK 29/100 | EXTREME 90/100 | Do nothing |
| 12 | UNI/USD | 3.795 | 57.17 | +0.32% | 2.79x | STRONG 84/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 740.44 | 92.03 | +0.09% | 4.00x | 20418 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | LTC/USD ⭐ | 39.39 | 74.49 | +0.66% | 4.89x | 21398 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SUI/USD ⭐ | 0.5858 | 70.95 | +0.51% | 13.33x | 3938 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.78511 | 68.18 | +0.15% | 1.04x | 22351 | MODERATE 69/100 | HIGH 62/100 | Watch |
| 5 | SOL/USD ⭐ | 58.15 | 68.06 | +0.19% | 2.09x | 33086 | STRONG 89/100 | HIGH 55/100 | Watch |
| 6 | XDG/USD ⭐ | 0.047983 | 64.40 | +0.25% | 2.21x | 4007 | STRONG 97/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, LTC/USD, SOL/USD, SUI/USD, XRP/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
