# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T13:08:21.777556+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47111951596
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 3cf2255d26feab0ce08de0d39c60f03e2c10218c (atomic ledger/results publication)
**Ledger generation:** 2863 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 2s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 7.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PAXG/USD | 3748.66 | 76.658 | 77.996 | +3.29% | +0.17% | 0.78x | 0.0 | 2026-12-03T13:08:19.836803+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 2 | CT/USD | 0.143 | 65.634 | 61.859 | +6.32% | +0.91% | 0.92x | 27.9 | 2026-12-03T13:08:19.836803+00:00 | Not calibrated | MODERATE 53/100 | EXTREME 86/100 | Do nothing | WATCH |
| 3 | XAUT/USD | 3743.3 | 55.475 | 58.540 | +3.06% | +0.17% | 0.61x | 0.3 | 2026-12-03T13:08:19.836803+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | INJ/USD | 6.11 | 54.967 | 42.716 | +1.43% | +4.21% | 0.12x | 19.7 | 2026-12-03T13:08:19.836803+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 86/100 | Do nothing | WATCH |
| 5 | XPL/USD | 0.0461 | 40.376 | 38.376 | +1.43% | +1.91% | 0.25x | 8.7 | 2026-12-03T13:08:19.836803+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | BAT/USD | 0.07128 | 39.511 | 28.607 | +0.64% | +2.02% | 1.08x | 15.5 | 2026-12-03T13:08:19.836803+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PAXG/USD | 77.996 | 3748.66 | +0.17% | 0.78x |
| 2 | CT/USD | 61.859 | 0.143 | +0.91% | 0.92x |
| 3 | XAUT/USD | 58.540 | 3743.3 | +0.17% | 0.61x |
| 4 | INJ/USD | 42.716 | 6.11 | +4.21% | 0.12x |
| 5 | XPL/USD | 38.376 | 0.0461 | +1.91% | 0.25x |
| 6 | BAT/USD | 28.607 | 0.07128 | +2.02% | 1.08x |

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

- Persisted scans: 2863; predictions: 26070; observations: 1736517.
- Matured sampled outcomes across 1/6/24/48h: 72719; gap abstentions: 27219. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 390 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 1; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47111951596 · **Generation:** 2863 · **Legacy run:** 47111951596
**Main quote time:** 2026-12-03T13:08:21.777556+00:00 · **Legacy report time:** 2026-12-03T13:09:03.306819+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PAXG/USD | 3748.66 | 76.66 | +0.17% | 0.78x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 2 | CT/USD | 0.143 | 65.63 | +0.91% | 0.92x | MODERATE 53/100 | EXTREME 86/100 | Do nothing |
| 3 | XAUT/USD | 3743.3 | 55.48 | +0.17% | 0.61x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 4 | INJ/USD | 6.11 | 54.97 | +4.21% | 0.12x | MODERATE 52/100 | EXTREME 86/100 | Do nothing |
| 5 | XPL/USD | 0.0461 | 40.38 | +1.91% | 0.25x | MODERATE 50/100 | VERY_HIGH 75/100 | Watch |
| 6 | BAT/USD ⭐ | 0.07128 | 39.51 | +2.02% | 1.08x | MODERATE 60/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BAT/USD ⭐ | 0.07129 | 35.44 | +2.02% | 1.08x | 2416 | MODERATE 53/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** BAT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
