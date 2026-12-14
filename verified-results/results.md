# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T23:28:24.133569+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49419005600
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5dd3b6ae73eab6f467353d81721bddf40251b7e6 (atomic ledger/results publication)
**Ledger generation:** 4173 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00728 | 68.950 | 72.135 | +7.69% | +0.41% | 0.47x | 27.5 | 2026-12-14T23:28:18.700119+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | STRK/USD | 0.04057 | 64.189 | 76.869 | +5.62% | -1.80% | 0.63x | 12.3 | 2026-12-14T23:28:18.700119+00:00 | Not calibrated | WEAK 32/100 | EXTREME 86/100 | Do nothing | WATCH |
| 3 | FIGHT/USD | 0.04077 | 61.075 | 57.914 | +7.80% | -0.44% | 1.54x | 41.9 | 2026-12-14T23:28:18.700119+00:00 | Not calibrated | WEAK 36/100 | EXTREME 88/100 | Do nothing | WATCH |
| 4 | XDC/USD | 0.02458 | 41.233 | 43.543 | +2.72% | +0.29% | 0.63x | 16.3 | 2026-12-14T23:28:18.700119+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | TRX/USD | 0.278182 | 41.136 | 42.546 | +0.72% | +0.17% | 0.77x | 1.3 | 2026-12-14T23:28:18.700119+00:00 | Not calibrated | WEAK 41/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 76.869 | 0.04057 | -1.80% | 0.63x |
| 2 | MON/USD | 72.135 | 0.00728 | +0.41% | 0.47x |
| 3 | FIGHT/USD | 57.914 | 0.04077 | -0.44% | 1.54x |
| 4 | XDC/USD | 43.543 | 0.02458 | +0.29% | 0.63x |
| 5 | TRX/USD | 42.546 | 0.278182 | +0.17% | 0.77x |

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

- Persisted scans: 4173; predictions: 40112; observations: 2524492.
- Matured sampled outcomes across 1/6/24/48h: 119611; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49419005600 · **Generation:** 4173 · **Legacy run:** 49419005600
**Main quote time:** 2026-12-14T23:28:24.133569+00:00 · **Legacy report time:** 2026-12-14T23:28:46.836925+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00728 | 68.95 | +0.41% | 0.47x | MODERATE 54/100 | VERY_HIGH 82/100 | Watch |
| 2 | STRK/USD | 0.04057 | 64.19 | -1.80% | 0.63x | WEAK 32/100 | EXTREME 86/100 | Do nothing |
| 3 | FIGHT/USD | 0.04077 | 61.08 | -0.44% | 1.54x | WEAK 36/100 | EXTREME 88/100 | Do nothing |
| 4 | XDC/USD | 0.02458 | 41.23 | +0.29% | 0.63x | MODERATE 46/100 | VERY_HIGH 81/100 | Watch |
| 5 | TRX/USD | 0.278182 | 41.14 | +0.17% | 0.77x | WEAK 41/100 | HIGH 62/100 | Watch |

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
