# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T14:39:26.715151+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47128234566
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** ec259576c0c2ba03e379259291a5fefeba9ec473 (atomic ledger/results publication)
**Ledger generation:** 2872 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.4714 | 124.753 | 92.791 | +10.50% | +4.39% | 2.00x | 14.4 | 2026-12-03T14:39:17.912603+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | INJ/USD | 6.45 | 115.073 | 89.838 | +7.07% | +2.05% | 3.31x | 4.7 | 2026-12-03T14:39:17.912603+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | PEPE/USD | 3.404e-06 | 85.133 | 61.450 | +1.55% | +1.74% | 2.95x | 8.8 | 2026-12-03T14:39:17.912603+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XPL/USD | 0.04776 | 84.967 | 64.853 | +5.08% | +1.02% | 6.23x | 8.4 | 2026-12-03T14:39:17.912603+00:00 | Not calibrated | STRONG 97/100 | HIGH 60/100 | Consider small entry | WATCH |
| 5 | BAT/USD | 0.07647 | 81.950 | 73.986 | +7.96% | +1.44% | 1.08x | 6.5 | 2026-12-03T14:39:17.912603+00:00 | Not calibrated | STRONG 76/100 | HIGH 67/100 | Watch | WATCH |
| 6 | PAXG/USD | 3747.43 | 81.473 | 76.986 | +3.25% | +0.45% | 1.22x | 1.6 | 2026-12-03T14:39:17.912603+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 7 | CT/USD | 0.145 | 79.894 | 66.305 | +7.81% | +0.97% | 1.87x | 20.7 | 2026-12-03T14:39:17.912603+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 8 | XAUT/USD | 3745.2 | 77.285 | 61.135 | +3.11% | +0.46% | 2.39x | 0.3 | 2026-12-03T14:39:17.912603+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | TRUMP/USD | 0.8599 | 70.297 | 64.938 | +10.87% | +1.59% | 0.74x | 40.9 | 2026-12-03T14:39:17.912603+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 92/100 | Do nothing | WATCH |
| 10 | OP/USD | 0.0745 | 68.579 | 55.898 | +3.95% | +1.68% | 1.43x | 9.4 | 2026-12-03T14:39:17.912603+00:00 | Not calibrated | STRONG 79/100 | HIGH 60/100 | Watch | WATCH |
| 11 | ARB/USD | 0.1214 | 65.659 | 56.893 | +4.21% | +2.03% | 0.86x | 16.5 | 2026-12-03T14:39:17.912603+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.05096 | 63.514 | 54.489 | +1.96% | +1.11% | 1.35x | 3.9 | 2026-12-03T14:39:17.912603+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 92.791 | 3.4714 | +4.39% | 2.00x |
| 2 | INJ/USD | 89.838 | 6.45 | +2.05% | 3.31x |
| 3 | PAXG/USD | 76.986 | 3747.43 | +0.45% | 1.22x |
| 4 | BAT/USD | 73.986 | 0.07647 | +1.44% | 1.08x |
| 5 | CT/USD | 66.305 | 0.145 | +0.97% | 1.87x |
| 6 | TRUMP/USD | 64.938 | 0.8599 | +1.59% | 0.74x |
| 7 | XPL/USD | 64.853 | 0.04776 | +1.02% | 6.23x |
| 8 | PEPE/USD | 61.450 | 3.404e-06 | +1.74% | 2.95x |
| 9 | XAUT/USD | 61.135 | 3745.2 | +0.46% | 2.39x |
| 10 | ARB/USD | 56.893 | 0.1214 | +2.03% | 0.86x |
| 11 | OP/USD | 55.898 | 0.0745 | +1.68% | 1.43x |
| 12 | HBAR/USD | 54.489 | 0.05096 | +1.11% | 1.35x |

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

- Persisted scans: 2872; predictions: 26167; observations: 1742007.
- Matured sampled outcomes across 1/6/24/48h: 72800; gap abstentions: 27435. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47128234566 · **Generation:** 2872 · **Legacy run:** 47128234566
**Main quote time:** 2026-12-03T14:39:26.715151+00:00 · **Legacy report time:** 2026-12-03T14:40:27.675961+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.4714 | 124.75 | +4.39% | 2.00x | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | INJ/USD ⭐ | 6.45 | 115.07 | +2.05% | 3.31x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PEPE/USD ⭐ | 3.404e-06 | 85.13 | +1.74% | 2.95x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XPL/USD | 0.04776 | 84.97 | +1.02% | 6.23x | STRONG 97/100 | HIGH 60/100 | Consider small entry |
| 5 | BAT/USD | 0.07647 | 81.95 | +1.44% | 1.08x | STRONG 76/100 | HIGH 67/100 | Watch |
| 6 | PAXG/USD ⭐ | 3747.43 | 81.47 | +0.45% | 1.22x | STRONG 86/100 | HIGH 62/100 | Watch |
| 7 | CT/USD ⭐ | 0.145 | 79.89 | +0.97% | 1.87x | STRONG 85/100 | VERY_HIGH 79/100 | Watch |
| 8 | XAUT/USD ⭐ | 3745.2 | 77.28 | +0.46% | 2.39x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | TRUMP/USD | 0.8599 | 70.30 | +1.59% | 0.74x | MODERATE 50/100 | EXTREME 92/100 | Do nothing |
| 10 | OP/USD ⭐ | 0.0745 | 68.58 | +1.68% | 1.43x | STRONG 89/100 | HIGH 60/100 | Watch |
| 11 | ARB/USD ⭐ | 0.1214 | 65.66 | +2.03% | 0.86x | MODERATE 68/100 | VERY_HIGH 73/100 | Watch |
| 12 | HBAR/USD ⭐ | 0.05096 | 63.51 | +1.11% | 1.35x | STRONG 87/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 6.421 | 100.00 | +1.26% | 6.81x | 10982 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 3.4767 | 96.62 | +2.52% | 2.01x | 46648 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | MORPHO/USD | 1.61041 | 88.47 | +2.83% | 3.40x | 3766 | STRONG 94/100 | HIGH 66/100 | Consider small entry |
| 4 | PAXG/USD ⭐ | 3749.72 | 87.69 | +0.70% | 1.43x | 6117 | STRONG 99/100 | HIGH 55/100 | Watch |
| 5 | XAUT/USD ⭐ | 3747.6 | 85.81 | +0.74% | 1.82x | 4256 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 6 | OP/USD ⭐ | 0.07456 | 77.63 | +1.76% | 1.15x | 2742 | STRONG 84/100 | HIGH 67/100 | Watch |
| 7 | ARB/USD ⭐ | 0.1215 | 75.78 | +3.23% | 1.31x | 1813 | STRONG 93/100 | VERY_HIGH 70/100 | Watch |
| 8 | CT/USD ⭐ | 0.1444 | 75.32 | +0.49% | 1.72x | 2870 | STRONG 78/100 | EXTREME 89/100 | Do nothing |
| 9 | HBAR/USD ⭐ | 0.05104 | 72.19 | +1.59% | 1.30x | 11895 | STRONG 91/100 | HIGH 55/100 | Watch |
| 10 | PEPE/USD ⭐ | 3.406e-06 | 68.08 | +2.34% | 1.37x | 9852 | STRONG 89/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NEAR/USD, INJ/USD, PEPE/USD, PAXG/USD, CT/USD, XAUT/USD, OP/USD, ARB/USD, HBAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
