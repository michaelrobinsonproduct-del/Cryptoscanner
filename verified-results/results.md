# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T14:11:44.249993+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52311046671
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 247e971bcec5ec657743f0dd6ec4bef38091221c (atomic ledger/results publication)
**Ledger generation:** 5676 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 33.546 | 97.563 | 77.221 | +4.22% | +1.07% | 79.03x | 6.0 | 2026-12-28T14:11:40.547488+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | RIVER/USD | 1.4125 | 64.541 | 56.106 | +6.12% | +1.80% | 0.94x | 38.8 | 2026-12-28T14:11:40.547488+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10513 | 62.937 | 60.680 | +2.86% | +0.11% | 1.17x | 2.9 | 2026-12-28T14:11:40.547488+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 4 | AKE/USD | 0.0003795 | 59.976 | 66.208 | +7.32% | +0.01% | 0.37x | 20.3 | 2026-12-28T14:11:40.547488+00:00 | Not calibrated | WEAK 40/100 | EXTREME 94/100 | Do nothing | WATCH |
| 5 | USELESS/USD | 0.11558 | 54.498 | 43.083 | +2.01% | +0.98% | 1.65x | 22.6 | 2026-12-28T14:11:40.547488+00:00 | Not calibrated | MODERATE 62/100 | HIGH 67/100 | Watch | WATCH |
| 6 | CAP/USD | 0.105336 | 54.457 | 46.033 | +4.03% | +1.66% | 1.01x | 40.8 | 2026-12-28T14:11:40.547488+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 84/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.71534 | 37.043 | 37.386 | +0.34% | -0.12% | 1.02x | 16.2 | 2026-12-28T14:11:40.547488+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 74/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 77.221 | 33.546 | +1.07% | 79.03x |
| 2 | AKE/USD | 66.208 | 0.0003795 | +0.01% | 0.37x |
| 3 | ALGO/USD | 60.680 | 0.10513 | +0.11% | 1.17x |
| 4 | RIVER/USD | 56.106 | 1.4125 | +1.80% | 0.94x |
| 5 | CAP/USD | 46.033 | 0.105336 | +1.66% | 1.01x |
| 6 | USELESS/USD | 43.083 | 0.11558 | +0.98% | 1.65x |
| 7 | DGAI/USD | 37.386 | 0.71534 | -0.12% | 1.02x |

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

- Persisted scans: 5676; predictions: 54475; observations: 3427615.
- Matured sampled outcomes across 1/6/24/48h: 166242; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52311046671 · **Generation:** 5676 · **Legacy run:** 52311046671
**Main quote time:** 2026-12-28T14:11:44.249993+00:00 · **Legacy report time:** 2026-12-28T14:12:10.892609+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 33.546 | 97.56 | +1.07% | 79.03x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | RIVER/USD | 1.4125 | 64.54 | +1.80% | 0.94x | MODERATE 47/100 | VERY_HIGH 79/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.10513 | 62.94 | +0.11% | 1.17x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 4 | AKE/USD | 0.0003795 | 59.98 | +0.01% | 0.37x | WEAK 40/100 | EXTREME 94/100 | Do nothing |
| 5 | USELESS/USD ⭐ | 0.11558 | 54.50 | +0.98% | 1.65x | STRONG 72/100 | HIGH 67/100 | Watch |
| 6 | CAP/USD ⭐ | 0.105336 | 54.46 | +1.66% | 1.01x | MODERATE 57/100 | VERY_HIGH 84/100 | Watch |
| 7 | DGAI/USD | 0.71534 | 37.04 | -0.12% | 1.02x | WEAK 24/100 | VERY_HIGH 74/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 33.494 | 93.60 | +1.07% | 79.03x | 6568 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CAP/USD ⭐ | 0.105313 | 79.97 | +1.66% | 1.01x | 6276 | STRONG 70/100 | VERY_HIGH 74/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.10539 | 73.14 | +0.11% | 1.17x | 5287 | STRONG 72/100 | HIGH 62/100 | Watch |
| 4 | USELESS/USD ⭐ | 0.11558 | 57.86 | +0.98% | 1.65x | 5423 | STRONG 74/100 | HIGH 67/100 | Watch |

**Same-run overlap:** VVV/USD, ALGO/USD, USELESS/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
