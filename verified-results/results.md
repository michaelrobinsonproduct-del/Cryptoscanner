# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T00:08:02.925447+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48901684186
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5b78ef99cfa0886c064d48eaf0a00219880c1fb2 (atomic ledger/results publication)
**Ledger generation:** 3846 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.5743 | 67.943 | 54.542 | +0.32% | +0.32% | 2.18x | 5.4 | 2026-12-12T00:07:54.969083+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XLM/USD | 0.123825 | 66.272 | 53.950 | +0.37% | -0.20% | 2.33x | 5.4 | 2026-12-12T00:07:54.969083+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XBT/USD | 47208.8 | 64.719 | 59.107 | +0.59% | +0.13% | 1.49x | 0.0 | 2026-12-12T00:07:54.969083+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SUI/USD | 0.5798 | 64.708 | 56.653 | +0.45% | -0.05% | 1.83x | 1.7 | 2026-12-12T00:07:54.969083+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SOL/USD | 57.49 | 62.391 | 56.574 | +0.35% | +0.21% | 1.48x | 1.7 | 2026-12-12T00:07:54.969083+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XRP/USD | 0.77709 | 59.116 | 57.648 | +0.39% | +0.06% | 1.11x | 0.1 | 2026-12-12T00:07:54.969083+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ETH/USD | 1452.68 | 57.471 | 56.358 | +0.27% | +0.10% | 1.06x | 1.0 | 2026-12-12T00:07:54.969083+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 8 | UNI/USD | 3.7863 | 51.117 | 35.759 | +0.39% | +0.07% | 2.90x | 5.3 | 2026-12-12T00:07:54.969083+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 9 | ZEC/USD | 720.65 | 50.893 | 56.054 | +0.52% | -0.05% | 0.51x | 5.1 | 2026-12-12T00:07:54.969083+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | BNB/USD | 447.09 | 49.121 | 37.224 | +0.35% | +0.15% | 2.12x | 3.1 | 2026-12-12T00:07:54.969083+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 11 | HYPE/USD | 60.05 | 48.217 | 56.975 | +0.40% | +0.05% | 0.10x | 1.7 | 2026-12-12T00:07:54.969083+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0475035 | 47.664 | 51.079 | +0.47% | +0.14% | 0.59x | 1.9 | 2026-12-12T00:07:54.969083+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 59.107 | 47208.8 | +0.13% | 1.49x |
| 2 | XRP/USD | 57.648 | 0.77709 | +0.06% | 1.11x |
| 3 | HYPE/USD | 56.975 | 60.05 | +0.05% | 0.10x |
| 4 | SUI/USD | 56.653 | 0.5798 | -0.05% | 1.83x |
| 5 | SOL/USD | 56.574 | 57.49 | +0.21% | 1.48x |
| 6 | ETH/USD | 56.358 | 1452.68 | +0.10% | 1.06x |
| 7 | ZEC/USD | 56.054 | 720.65 | -0.05% | 0.51x |
| 8 | NEAR/USD | 54.542 | 2.5743 | +0.32% | 2.18x |
| 9 | XLM/USD | 53.950 | 0.123825 | -0.20% | 2.33x |
| 10 | XDG/USD | 51.079 | 0.0475035 | +0.14% | 0.59x |
| 11 | BNB/USD | 37.224 | 447.09 | +0.15% | 2.12x |
| 12 | UNI/USD | 35.759 | 3.7863 | +0.07% | 2.90x |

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

- Persisted scans: 3846; predictions: 36403; observations: 2327731.
- Matured sampled outcomes across 1/6/24/48h: 104775; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 760 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48901684186 · **Generation:** 3846 · **Legacy run:** 48901684186
**Main quote time:** 2026-12-12T00:08:02.925447+00:00 · **Legacy report time:** 2026-12-12T00:08:54.811944+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.5743 | 67.94 | +0.32% | 2.18x | STRONG 89/100 | HIGH 55/100 | Watch |
| 2 | XLM/USD | 0.123825 | 66.27 | -0.20% | 2.33x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 3 | XBT/USD ⭐ | 47208.8 | 64.72 | +0.13% | 1.49x | STRONG 77/100 | HIGH 55/100 | Watch |
| 4 | SUI/USD | 0.5798 | 64.71 | -0.05% | 1.83x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 5 | SOL/USD ⭐ | 57.49 | 62.39 | +0.21% | 1.48x | STRONG 86/100 | HIGH 55/100 | Watch |
| 6 | XRP/USD ⭐ | 0.77709 | 59.12 | +0.06% | 1.11x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 7 | ETH/USD ⭐ | 1452.68 | 57.47 | +0.10% | 1.06x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 8 | UNI/USD | 3.7863 | 51.12 | +0.07% | 2.90x | STRONG 71/100 | HIGH 60/100 | Watch |
| 9 | ZEC/USD | 720.65 | 50.89 | -0.05% | 0.51x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | BNB/USD ⭐ | 447.09 | 49.12 | +0.15% | 2.12x | STRONG 80/100 | HIGH 60/100 | Watch |
| 11 | HYPE/USD | 60.05 | 48.22 | +0.05% | 0.10x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 12 | XDG/USD | 0.0475035 | 47.66 | +0.14% | 0.59x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47233.1 | 62.02 | +0.13% | 1.49x | 159912 | STRONG 76/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD ⭐ | 1452.69 | 55.63 | +0.10% | 1.06x | 39127 | MODERATE 63/100 | HIGH 62/100 | Watch |
| 3 | SOL/USD ⭐ | 57.48 | 55.04 | +0.21% | 1.48x | 37454 | STRONG 83/100 | HIGH 55/100 | Watch |
| 4 | XRP/USD ⭐ | 0.77653 | 54.89 | +0.06% | 1.11x | 26447 | MODERATE 62/100 | HIGH 62/100 | Watch |
| 5 | BNB/USD ⭐ | 447.09 | 46.35 | +0.15% | 2.12x | 3480 | STRONG 78/100 | HIGH 60/100 | Watch |

**Same-run overlap:** XBT/USD, SOL/USD, XRP/USD, ETH/USD, BNB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
