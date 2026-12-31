# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T23:26:45.699092+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53054490528
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c12d3a72a4d318f6c11b2cfa4972baf47fce5a07 (atomic ledger/results publication)
**Ledger generation:** 6096 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.10616 | 103.390 | 99.529 | +9.07% | +0.69% | 1.04x | 0.9 | 2026-12-31T23:26:39.310409+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 2 | HYPE/USD | 69.96 | 90.197 | 94.379 | +5.73% | +0.07% | 0.55x | 1.4 | 2026-12-31T23:26:39.310409+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.00368 | 89.506 | 86.485 | +5.69% | -0.14% | 1.37x | 10.9 | 2026-12-31T23:26:39.310409+00:00 | Not calibrated | MODERATE 60/100 | HIGH 67/100 | Watch | WATCH |
| 4 | ZEC/USD | 1011.09 | 80.576 | 81.278 | +3.87% | -0.17% | 1.02x | 1.7 | 2026-12-31T23:26:39.310409+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 5 | STRK/USD | 0.07732 | 80.207 | 84.655 | +5.07% | -0.27% | 0.69x | 11.7 | 2026-12-31T23:26:39.310409+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | PAXG/USD | 3554.07 | 56.102 | 49.938 | +1.34% | -0.02% | 1.63x | 1.3 | 2026-12-31T23:26:39.310409+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ACU/USD | 0.1102 | 52.198 | 57.215 | +4.85% | -0.09% | 0.54x | 18.2 | 2026-12-31T23:26:39.310409+00:00 | Not calibrated | WEAK 26/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | DGAI/USD | 0.72754 | 44.260 | 45.178 | +1.51% | -0.47% | 1.14x | 19.9 | 2026-12-31T23:26:39.310409+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 99.529 | 0.10616 | +0.69% | 1.04x |
| 2 | HYPE/USD | 94.379 | 69.96 | +0.07% | 0.55x |
| 3 | PUMP/USD | 86.485 | 0.00368 | -0.14% | 1.37x |
| 4 | STRK/USD | 84.655 | 0.07732 | -0.27% | 0.69x |
| 5 | ZEC/USD | 81.278 | 1011.09 | -0.17% | 1.02x |
| 6 | ACU/USD | 57.215 | 0.1102 | -0.09% | 0.54x |
| 7 | PAXG/USD | 49.938 | 3554.07 | -0.02% | 1.63x |
| 8 | DGAI/USD | 45.178 | 0.72754 | -0.47% | 1.14x |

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

- Persisted scans: 6096; predictions: 59110; observations: 3681627.
- Matured sampled outcomes across 1/6/24/48h: 182729; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1334 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 16; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53054490528 · **Generation:** 6096 · **Legacy run:** 53054490528
**Main quote time:** 2026-12-31T23:26:45.699092+00:00 · **Legacy report time:** 2026-12-31T23:27:35.847051+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.10616 | 103.39 | +0.69% | 1.04x | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | HYPE/USD | 69.96 | 90.20 | +0.07% | 0.55x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 3 | PUMP/USD | 0.00368 | 89.51 | -0.14% | 1.37x | MODERATE 60/100 | HIGH 67/100 | Watch |
| 4 | ZEC/USD | 1011.09 | 80.58 | -0.17% | 1.02x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 5 | STRK/USD | 0.07732 | 80.21 | -0.27% | 0.69x | WEAK 40/100 | VERY_HIGH 82/100 | Watch |
| 6 | PAXG/USD | 3554.07 | 56.10 | -0.02% | 1.63x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 7 | ACU/USD | 0.1102 | 52.20 | -0.09% | 0.54x | WEAK 26/100 | EXTREME 87/100 | Do nothing |
| 8 | DGAI/USD | 0.72754 | 44.26 | -0.47% | 1.14x | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.10611 | 96.58 | +0.69% | 1.04x | 22917 | STRONG 93/100 | HIGH 62/100 | Watch |

**Same-run overlap:** CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
