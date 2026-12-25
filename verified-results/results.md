# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T03:25:36.098528+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51716022367
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fc86486d8cb43360bbbb99226adb8e39fc04bd74 (atomic ledger/results publication)
**Ledger generation:** 5338 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | BAT/USD | 0.06761 | 83.254 | 65.383 | +7.95% | +1.39% | 2.09x | 23.8 | 2026-12-25T03:25:28.660599+00:00 | Not calibrated | STRONG 87/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | XBT/USD | 49335.6 | 73.299 | 57.162 | +0.31% | +0.23% | 2.82x | 0.0 | 2026-12-25T03:25:28.660599+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XMR/USD | 389.2 | 70.651 | 62.513 | +1.31% | -0.16% | 1.89x | 3.3 | 2026-12-25T03:25:28.660599+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ZEC/USD | 812.65 | 63.757 | 55.559 | +0.55% | +0.93% | 1.35x | 6.6 | 2026-12-25T03:25:28.660599+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1328 | 63.146 | 61.944 | +1.53% | +1.07% | 0.59x | 7.5 | 2026-12-25T03:25:28.660599+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.03749 | 61.115 | 69.860 | +3.25% | -0.11% | 0.18x | 2.7 | 2026-12-25T03:25:28.660599+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.2594 | 58.817 | 57.149 | +0.65% | +0.28% | 1.03x | 4.9 | 2026-12-25T03:25:28.660599+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 8 | CAP/USD | 0.096283 | 53.843 | 36.464 | +0.45% | +0.48% | 2.73x | 3.4 | 2026-12-25T03:25:28.660599+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 9 | CC/USD | 0.08393 | 52.339 | 47.058 | +1.73% | +0.44% | 1.31x | 1.2 | 2026-12-25T03:25:28.660599+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 10 | SOL/USD | 61.38 | 51.922 | 56.359 | +0.31% | +0.15% | 0.48x | 1.6 | 2026-12-25T03:25:28.660599+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | BNB/USD | 464.73 | 49.259 | 36.834 | +0.29% | +0.24% | 2.12x | 2.2 | 2026-12-25T03:25:28.660599+00:00 | Not calibrated | STRONG 80/100 | HIGH 60/100 | Watch | WATCH |
| 12 | JTO/USD | 0.17055 | 37.383 | 45.560 | +3.05% | -0.07% | 0.22x | 13.5 | 2026-12-25T03:25:28.660599+00:00 | Not calibrated | WEAK 19/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 69.860 | 0.03749 | -0.11% | 0.18x |
| 2 | BAT/USD | 65.383 | 0.06761 | +1.39% | 2.09x |
| 3 | XMR/USD | 62.513 | 389.2 | -0.16% | 1.89x |
| 4 | ENA/USD | 61.944 | 0.1328 | +1.07% | 0.59x |
| 5 | XBT/USD | 57.162 | 49335.6 | +0.23% | 2.82x |
| 6 | NEAR/USD | 57.149 | 2.2594 | +0.28% | 1.03x |
| 7 | SOL/USD | 56.359 | 61.38 | +0.15% | 0.48x |
| 8 | ZEC/USD | 55.559 | 812.65 | +0.93% | 1.35x |
| 9 | CC/USD | 47.058 | 0.08393 | +0.44% | 1.31x |
| 10 | JTO/USD | 45.560 | 0.17055 | -0.07% | 0.22x |
| 11 | BNB/USD | 36.834 | 464.73 | +0.24% | 2.12x |
| 12 | CAP/USD | 36.464 | 0.096283 | +0.48% | 2.73x |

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

- Persisted scans: 5338; predictions: 51761; observations: 3223624.
- Matured sampled outcomes across 1/6/24/48h: 153847; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51716022367 · **Generation:** 5338 · **Legacy run:** 51716022367
**Main quote time:** 2026-12-25T03:25:36.098528+00:00 · **Legacy report time:** 2026-12-25T03:26:00.617429+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | BAT/USD ⭐ | 0.06761 | 83.25 | +1.39% | 2.09x | STRONG 97/100 | VERY_HIGH 72/100 | Watch |
| 2 | XBT/USD ⭐ | 49335.6 | 73.30 | +0.23% | 2.82x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XMR/USD | 389.2 | 70.65 | -0.16% | 1.89x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 4 | ZEC/USD | 812.65 | 63.76 | +0.93% | 1.35x | STRONG 77/100 | HIGH 55/100 | Watch |
| 5 | ENA/USD | 0.1328 | 63.15 | +1.07% | 0.59x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 6 | NIGHT/USD | 0.03749 | 61.12 | -0.11% | 0.18x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 7 | NEAR/USD ⭐ | 2.2594 | 58.82 | +0.28% | 1.03x | STRONG 74/100 | HIGH 62/100 | Watch |
| 8 | CAP/USD | 0.096283 | 53.84 | +0.48% | 2.73x | STRONG 82/100 | HIGH 60/100 | Watch |
| 9 | CC/USD ⭐ | 0.08393 | 52.34 | +0.44% | 1.31x | STRONG 81/100 | HIGH 60/100 | Watch |
| 10 | SOL/USD | 61.38 | 51.92 | +0.15% | 0.48x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 11 | BNB/USD | 464.73 | 49.26 | +0.24% | 2.12x | STRONG 80/100 | HIGH 60/100 | Watch |
| 12 | JTO/USD | 0.17055 | 37.38 | -0.07% | 0.22x | WEAK 19/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BAT/USD ⭐ | 0.06732 | 79.92 | +1.39% | 2.09x | 2878 | STRONG 95/100 | VERY_HIGH 72/100 | Watch |
| 2 | XBT/USD ⭐ | 49317.5 | 63.18 | +0.23% | 2.82x | 168771 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 3 | CC/USD ⭐ | 0.08395 | 61.58 | +0.44% | 1.31x | 6535 | STRONG 86/100 | HIGH 60/100 | Watch |
| 4 | KAS/USD | 0.025 | 58.70 | +0.68% | 2.45x | 2621 | STRONG 79/100 | HIGH 66/100 | Watch |
| 5 | NEAR/USD ⭐ | 2.2592 | 50.96 | +0.28% | 1.03x | 10516 | STRONG 70/100 | HIGH 62/100 | Watch |

**Same-run overlap:** BAT/USD, XBT/USD, NEAR/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
