# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T19:27:51.771337+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51148415236
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c628517a0a208de34317cb2231c9470c9f4a95b8 (atomic ledger/results publication)
**Ledger generation:** 5058 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10435 | 108.399 | 98.562 | +8.26% | -1.03% | 4.65x | 2.9 | 2026-12-22T19:27:43.850274+00:00 | Not calibrated | STRONG 80/100 | HIGH 65/100 | Watch | WATCH |
| 2 | XBT/USD | 45187.8 | 66.837 | 57.945 | +0.42% | +0.14% | 1.82x | 0.0 | 2026-12-22T19:27:43.850274+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 3 | TRX/USD | 0.278814 | 64.104 | 48.597 | +0.49% | +0.10% | 5.66x | 4.4 | 2026-12-22T19:27:43.850274+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 4 | MON/USD | 0.0078 | 58.589 | 62.330 | +4.98% | +0.26% | 0.50x | 12.8 | 2026-12-22T19:27:43.850274+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | ONDO/USD | 0.15176 | 56.352 | 67.751 | +2.76% | -1.05% | 0.39x | 13.2 | 2026-12-22T19:27:43.850274+00:00 | Not calibrated | WEAK 28/100 | EXTREME 86/100 | Do nothing | WATCH |
| 6 | CC/USD | 0.08205 | 51.935 | 57.517 | +2.23% | -0.41% | 0.65x | 1.2 | 2026-12-22T19:27:43.850274+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | PEARL/USD | 1.4254 | 41.530 | 37.905 | +0.44% | -0.15% | 1.44x | 4.2 | 2026-12-22T19:27:43.850274+00:00 | Not calibrated | WEAK 41/100 | HIGH 61/100 | Watch | WATCH |
| 8 | DCR/USD | 7.422 | 37.092 | 39.973 | +1.67% | +0.16% | 0.63x | 5.4 | 2026-12-22T19:27:43.850274+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 9 | CAP/USD | 0.096649 | 35.177 | 38.907 | +1.19% | +0.00% | 0.62x | 5.8 | 2026-12-22T19:27:43.850274+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | BNB/USD | 442.29 | 33.779 | 38.894 | +0.29% | +0.02% | 0.48x | 1.4 | 2026-12-22T19:27:43.850274+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | W/USD | 0.006187 | 27.364 | 32.860 | +1.06% | +0.05% | 0.43x | 11.3 | 2026-12-22T19:27:43.850274+00:00 | Not calibrated | WEAK 29/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | ATOM/USD | 0.9121 | 26.107 | 34.575 | +1.38% | -0.07% | 0.19x | 13.2 | 2026-12-22T19:27:43.850274+00:00 | Not calibrated | WEAK 13/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 98.562 | 0.10435 | -1.03% | 4.65x |
| 2 | ONDO/USD | 67.751 | 0.15176 | -1.05% | 0.39x |
| 3 | MON/USD | 62.330 | 0.0078 | +0.26% | 0.50x |
| 4 | XBT/USD | 57.945 | 45187.8 | +0.14% | 1.82x |
| 5 | CC/USD | 57.517 | 0.08205 | -0.41% | 0.65x |
| 6 | TRX/USD | 48.597 | 0.278814 | +0.10% | 5.66x |
| 7 | DCR/USD | 39.973 | 7.422 | +0.16% | 0.63x |
| 8 | CAP/USD | 38.907 | 0.096649 | +0.00% | 0.62x |
| 9 | BNB/USD | 38.894 | 442.29 | +0.02% | 0.48x |
| 10 | PEARL/USD | 37.905 | 1.4254 | -0.15% | 1.44x |
| 11 | ATOM/USD | 34.575 | 0.9121 | -0.07% | 0.19x |
| 12 | W/USD | 32.860 | 0.006187 | +0.05% | 0.43x |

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

- Persisted scans: 5058; predictions: 49321; observations: 3055258.
- Matured sampled outcomes across 1/6/24/48h: 144144; gap abstentions: 49178. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1008 (sampled only; not a success-rate estimate).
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

**Writer:** 51148415236 · **Generation:** 5058 · **Legacy run:** 51148415236
**Main quote time:** 2026-12-22T19:27:51.771337+00:00 · **Legacy report time:** 2026-12-22T19:28:27.668011+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10435 | 108.40 | -1.03% | 4.65x | STRONG 80/100 | HIGH 65/100 | Watch |
| 2 | XBT/USD ⭐ | 45187.8 | 66.84 | +0.14% | 1.82x | STRONG 78/100 | HIGH 55/100 | Watch |
| 3 | TRX/USD ⭐ | 0.278814 | 64.10 | +0.10% | 5.66x | STRONG 87/100 | HIGH 55/100 | Watch |
| 4 | MON/USD | 0.0078 | 58.59 | +0.26% | 0.50x | MODERATE 54/100 | VERY_HIGH 81/100 | Watch |
| 5 | ONDO/USD | 0.15176 | 56.35 | -1.05% | 0.39x | WEAK 28/100 | EXTREME 86/100 | Do nothing |
| 6 | CC/USD | 0.08205 | 51.93 | -0.41% | 0.65x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | PEARL/USD | 1.4254 | 41.53 | -0.15% | 1.44x | WEAK 41/100 | HIGH 61/100 | Watch |
| 8 | DCR/USD | 7.422 | 37.09 | +0.16% | 0.63x | WEAK 39/100 | VERY_HIGH 82/100 | Watch |
| 9 | CAP/USD | 0.096649 | 35.18 | +0.00% | 0.62x | WEAK 38/100 | VERY_HIGH 75/100 | Watch |
| 10 | BNB/USD | 442.29 | 33.78 | +0.02% | 0.48x | WEAK 37/100 | VERY_HIGH 70/100 | Watch |
| 11 | W/USD | 0.006187 | 27.36 | +0.05% | 0.43x | WEAK 29/100 | EXTREME 88/100 | Do nothing |
| 12 | ATOM/USD | 0.9121 | 26.11 | -0.07% | 0.19x | WEAK 13/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 45206.5 | 61.22 | +0.14% | 1.82x | 152265 | STRONG 76/100 | HIGH 55/100 | Watch |
| 2 | TRX/USD ⭐ | 0.278814 | 57.68 | +0.10% | 5.66x | 5443 | STRONG 84/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XBT/USD, TRX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
