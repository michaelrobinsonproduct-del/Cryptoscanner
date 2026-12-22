# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T10:08:17.698611+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51029436481
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7415a87f354548c204463a7c5bf89db48d72271f (atomic ledger/results publication)
**Ledger generation:** 5003 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.15563 | 88.038 | 87.533 | +5.38% | +0.12% | 0.99x | 10.3 | 2026-12-22T10:08:11.551129+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 2 | CC/USD | 0.08578 | 79.283 | 78.484 | +6.88% | +0.05% | 1.06x | 8.2 | 2026-12-22T10:08:11.551129+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10053 | 73.819 | 78.599 | +4.30% | +0.85% | 0.10x | 12.9 | 2026-12-22T10:08:11.551129+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | WLD/USD | 0.2556 | 72.371 | 72.423 | +6.90% | +0.04% | 0.98x | 19.6 | 2026-12-22T10:08:11.551129+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 5 | INJ/USD | 4.995 | 60.627 | 44.926 | +1.83% | +0.14% | 9.65x | 8.0 | 2026-12-22T10:08:11.551129+00:00 | Not calibrated | STRONG 75/100 | HIGH 60/100 | Watch | WATCH |
| 6 | XBT/USD | 45326.9 | 58.166 | 60.109 | +0.73% | +0.16% | 0.73x | 0.0 | 2026-12-22T10:08:11.551129+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | DCR/USD | 7.434 | 56.171 | 40.430 | +1.84% | +0.15% | 4.20x | 6.7 | 2026-12-22T10:08:11.551129+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |
| 8 | DGAI/USD | 0.72494 | 55.767 | 58.283 | +2.90% | -0.29% | 0.89x | 11.0 | 2026-12-22T10:08:11.551129+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 9 | HYPE/USD | 65.65 | 52.991 | 58.631 | +0.74% | +0.17% | 0.35x | 3.1 | 2026-12-22T10:08:11.551129+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ZEC/USD | 611.9 | 49.962 | 57.321 | +0.44% | +0.12% | 0.20x | 1.5 | 2026-12-22T10:08:11.551129+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | CAP/USD | 0.096731 | 47.307 | 38.716 | +1.28% | +0.38% | 1.67x | 4.5 | 2026-12-22T10:08:11.551129+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |
| 12 | BNB/USD | 442.64 | 35.027 | 37.303 | +0.37% | +0.13% | 0.71x | 1.6 | 2026-12-22T10:08:11.551129+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 87.533 | 0.15563 | +0.12% | 0.99x |
| 2 | ALGO/USD | 78.599 | 0.10053 | +0.85% | 0.10x |
| 3 | CC/USD | 78.484 | 0.08578 | +0.05% | 1.06x |
| 4 | WLD/USD | 72.423 | 0.2556 | +0.04% | 0.98x |
| 5 | XBT/USD | 60.109 | 45326.9 | +0.16% | 0.73x |
| 6 | HYPE/USD | 58.631 | 65.65 | +0.17% | 0.35x |
| 7 | DGAI/USD | 58.283 | 0.72494 | -0.29% | 0.89x |
| 8 | ZEC/USD | 57.321 | 611.9 | +0.12% | 0.20x |
| 9 | INJ/USD | 44.926 | 4.995 | +0.14% | 9.65x |
| 10 | DCR/USD | 40.430 | 7.434 | +0.15% | 4.20x |
| 11 | CAP/USD | 38.716 | 0.096731 | +0.38% | 1.67x |
| 12 | BNB/USD | 37.303 | 442.64 | +0.13% | 0.71x |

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

- Persisted scans: 5003; predictions: 48691; observations: 3022919.
- Matured sampled outcomes across 1/6/24/48h: 142654; gap abstentions: 48780. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1000 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51029436481 · **Generation:** 5003 · **Legacy run:** 51029436481
**Main quote time:** 2026-12-22T10:08:17.698611+00:00 · **Legacy report time:** 2026-12-22T10:09:07.591779+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD | 0.15563 | 88.04 | +0.12% | 0.99x | MODERATE 59/100 | HIGH 68/100 | Watch |
| 2 | CC/USD | 0.08578 | 79.28 | +0.05% | 1.06x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 3 | ALGO/USD | 0.10053 | 73.82 | +0.85% | 0.10x | MODERATE 62/100 | VERY_HIGH 76/100 | Watch |
| 4 | WLD/USD | 0.2556 | 72.37 | +0.04% | 0.98x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 5 | INJ/USD | 4.995 | 60.63 | +0.14% | 9.65x | STRONG 75/100 | HIGH 60/100 | Watch |
| 6 | XBT/USD | 45326.9 | 58.17 | +0.16% | 0.73x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 7 | DCR/USD | 7.434 | 56.17 | +0.15% | 4.20x | STRONG 73/100 | HIGH 67/100 | Watch |
| 8 | DGAI/USD | 0.72494 | 55.77 | -0.29% | 0.89x | WEAK 28/100 | VERY_HIGH 74/100 | Do nothing |
| 9 | HYPE/USD | 65.65 | 52.99 | +0.17% | 0.35x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 10 | ZEC/USD | 611.9 | 49.96 | +0.12% | 0.20x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 11 | CAP/USD | 0.096731 | 47.31 | +0.38% | 1.67x | MODERATE 69/100 | HIGH 60/100 | Watch |
| 12 | BNB/USD | 442.64 | 35.03 | +0.13% | 0.71x | WEAK 38/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
