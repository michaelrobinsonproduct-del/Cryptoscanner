# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T00:25:32.370237+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49045009767
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 918ade336cbc48c34a4bbf04a44a8ae2218b2f96 (atomic ledger/results publication)
**Ledger generation:** 3951 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GIGA/USD | 0.0015 | 90.367 | 69.898 | +6.01% | +7.59% | 0.55x | 6.7 | 2026-12-13T00:25:25.847630+00:00 | Not calibrated | STRONG 75/100 | EXTREME 92/100 | Do nothing | WATCH |
| 2 | ZEC/USD | 720.54 | 75.339 | 59.688 | +0.92% | +1.06% | 2.04x | 3.5 | 2026-12-13T00:25:25.847630+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 59.52 | 73.740 | 56.035 | +0.39% | +0.54% | 5.30x | 3.4 | 2026-12-13T00:25:25.847630+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XRP/USD | 0.78207 | 72.944 | 58.893 | +0.63% | +0.48% | 2.17x | 1.0 | 2026-12-13T00:25:25.847630+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | SOL/USD | 57.43 | 72.305 | 58.298 | +0.60% | +0.49% | 2.16x | 1.7 | 2026-12-13T00:25:25.847630+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | LTC/USD | 40.21 | 68.613 | 59.013 | +0.93% | +0.65% | 1.64x | 5.0 | 2026-12-13T00:25:25.847630+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ADA/USD | 0.124119 | 61.718 | 43.596 | +0.55% | +0.62% | 4.59x | 3.8 | 2026-12-13T00:25:25.847630+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.09286 | 60.277 | 46.442 | +0.34% | +0.85% | 1.96x | 6.5 | 2026-12-13T00:25:25.847630+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5814 | 60.218 | 43.145 | +0.52% | +0.41% | 5.40x | 3.4 | 2026-12-13T00:25:25.847630+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 10 | ETH/USD | 1462.56 | 54.742 | 57.391 | +0.35% | +0.26% | 0.60x | 0.1 | 2026-12-13T00:25:25.847630+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | NEAR/USD | 2.4982 | 54.688 | 54.664 | +1.01% | +0.88% | 0.56x | 4.4 | 2026-12-13T00:25:25.847630+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XBT/USD | 47724.6 | 54.494 | 56.782 | +0.26% | +0.20% | 0.67x | 0.0 | 2026-12-13T00:25:25.847630+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | GIGA/USD | 69.898 | 0.0015 | +7.59% | 0.55x |
| 2 | ZEC/USD | 59.688 | 720.54 | +1.06% | 2.04x |
| 3 | LTC/USD | 59.013 | 40.21 | +0.65% | 1.64x |
| 4 | XRP/USD | 58.893 | 0.78207 | +0.48% | 2.17x |
| 5 | SOL/USD | 58.298 | 57.43 | +0.49% | 2.16x |
| 6 | ETH/USD | 57.391 | 1462.56 | +0.26% | 0.60x |
| 7 | XBT/USD | 56.782 | 47724.6 | +0.20% | 0.67x |
| 8 | HYPE/USD | 56.035 | 59.52 | +0.54% | 5.30x |
| 9 | NEAR/USD | 54.664 | 2.4982 | +0.88% | 0.56x |
| 10 | ALGO/USD | 46.442 | 0.09286 | +0.85% | 1.96x |
| 11 | ADA/USD | 43.596 | 0.124119 | +0.62% | 4.59x |
| 12 | SUI/USD | 43.145 | 0.5814 | +0.41% | 5.40x |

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

- Persisted scans: 3951; predictions: 37640; observations: 2390858.
- Matured sampled outcomes across 1/6/24/48h: 109774; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 883 (sampled only; not a success-rate estimate).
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

**Writer:** 49045009767 · **Generation:** 3951 · **Legacy run:** 49045009767
**Main quote time:** 2026-12-13T00:25:32.370237+00:00 · **Legacy report time:** 2026-12-13T00:26:17.470139+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GIGA/USD | 0.0015 | 90.37 | +7.59% | 0.55x | STRONG 75/100 | EXTREME 92/100 | Do nothing |
| 2 | ZEC/USD ⭐ | 720.54 | 75.34 | +1.06% | 2.04x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 59.52 | 73.74 | +0.54% | 5.30x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.78207 | 72.94 | +0.48% | 2.17x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SOL/USD ⭐ | 57.43 | 72.31 | +0.49% | 2.16x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | LTC/USD ⭐ | 40.21 | 68.61 | +0.65% | 1.64x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 7 | ADA/USD | 0.124119 | 61.72 | +0.62% | 4.59x | STRONG 86/100 | HIGH 55/100 | Watch |
| 8 | ALGO/USD | 0.09286 | 60.28 | +0.85% | 1.96x | STRONG 75/100 | HIGH 55/100 | Watch |
| 9 | SUI/USD ⭐ | 0.5814 | 60.22 | +0.41% | 5.40x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 10 | ETH/USD | 1462.56 | 54.74 | +0.26% | 0.60x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 11 | NEAR/USD | 2.4982 | 54.69 | +0.88% | 0.56x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 12 | XBT/USD | 47724.6 | 54.49 | +0.20% | 0.67x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.7819 | 63.59 | +0.48% | 2.17x | 15108 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 720.67 | 63.05 | +1.06% | 2.04x | 13196 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 57.41 | 61.33 | +0.49% | 2.16x | 25437 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 4 | HYPE/USD ⭐ | 59.52 | 59.56 | +0.54% | 5.30x | 6548 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 5 | LTC/USD ⭐ | 40.18 | 56.77 | +0.65% | 1.64x | 15434 | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 6 | SUI/USD ⭐ | 0.5815 | 55.98 | +0.41% | 5.40x | 3023 | STRONG 93/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, HYPE/USD, XRP/USD, SOL/USD, LTC/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
