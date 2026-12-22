# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T13:53:30.726897+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51073964046
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** dc2e9c31cb141d3598395fe0a48bac511fbdcea5 (atomic ledger/results publication)
**Ledger generation:** 5025 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 588; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.1022 | 87.816 | 91.815 | +6.03% | +0.35% | 0.42x | 10.8 | 2026-12-22T13:53:22.726738+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15167 | 64.203 | 69.298 | +2.70% | -0.31% | 0.64x | 9.2 | 2026-12-22T13:53:22.726738+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.73003 | 59.851 | 59.554 | +3.63% | -0.05% | 1.05x | 18.5 | 2026-12-22T13:53:22.726738+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | XBT/USD | 45115.9 | 54.464 | 56.826 | +0.26% | -0.10% | 0.81x | 0.0 | 2026-12-22T13:53:22.726738+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | LTC/USD | 41.96 | 50.402 | 52.791 | +0.72% | +0.07% | 0.73x | 2.4 | 2026-12-22T13:53:22.726738+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | TRX/USD | 0.278291 | 49.669 | 48.070 | +0.30% | +0.00% | 1.16x | 1.3 | 2026-12-22T13:53:22.726738+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 7 | WLD/USD | 0.245 | 47.435 | 52.689 | +2.47% | -0.97% | 0.96x | 8.2 | 2026-12-22T13:53:22.726738+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | CC/USD | 0.0817 | 42.636 | 47.448 | +1.79% | -0.26% | 0.65x | 7.3 | 2026-12-22T13:53:22.726738+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | DCR/USD | 7.445 | 32.228 | 39.500 | +1.99% | +0.16% | 0.19x | 10.8 | 2026-12-22T13:53:22.726738+00:00 | Not calibrated | WEAK 31/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 91.815 | 0.1022 | +0.35% | 0.42x |
| 2 | ONDO/USD | 69.298 | 0.15167 | -0.31% | 0.64x |
| 3 | DGAI/USD | 59.554 | 0.73003 | -0.05% | 1.05x |
| 4 | XBT/USD | 56.826 | 45115.9 | -0.10% | 0.81x |
| 5 | LTC/USD | 52.791 | 41.96 | +0.07% | 0.73x |
| 6 | WLD/USD | 52.689 | 0.245 | -0.97% | 0.96x |
| 7 | TRX/USD | 48.070 | 0.278291 | +0.00% | 1.16x |
| 8 | CC/USD | 47.448 | 0.0817 | -0.26% | 0.65x |
| 9 | DCR/USD | 39.500 | 7.445 | +0.16% | 0.19x |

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

- Persisted scans: 5025; predictions: 48945; observations: 3035730.
- Matured sampled outcomes across 1/6/24/48h: 143244; gap abstentions: 48938. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 51073964046 · **Generation:** 5025 · **Legacy run:** 51073964046
**Main quote time:** 2026-12-22T13:53:30.726897+00:00 · **Legacy report time:** 2026-12-22T13:54:17.547326+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.1022 | 87.82 | +0.35% | 0.42x | MODERATE 69/100 | VERY_HIGH 76/100 | Watch |
| 2 | ONDO/USD | 0.15167 | 64.20 | -0.31% | 0.64x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 3 | DGAI/USD | 0.73003 | 59.85 | -0.05% | 1.05x | WEAK 35/100 | VERY_HIGH 74/100 | Watch |
| 4 | XBT/USD | 45115.9 | 54.46 | -0.10% | 0.81x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 5 | LTC/USD | 41.96 | 50.40 | +0.07% | 0.73x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 6 | TRX/USD | 0.278291 | 49.67 | +0.00% | 1.16x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 7 | WLD/USD | 0.245 | 47.43 | -0.97% | 0.96x | WEAK 29/100 | HIGH 68/100 | Do nothing |
| 8 | CC/USD | 0.0817 | 42.64 | -0.26% | 0.65x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | DCR/USD | 7.445 | 32.23 | +0.16% | 0.19x | WEAK 31/100 | EXTREME 88/100 | Do nothing |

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
