# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T09:26:53.099909+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47632953739
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 23a7b5f4676cef603dfe4f667e930335377af01f (atomic ledger/results publication)
**Ledger generation:** 3225 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DRV/USD | 0.3501 | 88.915 | 78.664 | +6.23% | +0.11% | 1.97x | 2.3 | 2026-12-06T09:26:44.391319+00:00 | Not calibrated | STRONG 79/100 | HIGH 60/100 | Watch | WATCH |
| 2 | TAO/USD | 149.1432 | 88.576 | 74.791 | +3.48% | +0.27% | 2.24x | 9.1 | 2026-12-06T09:26:44.391319+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | PEPE/USD | 3.152e-06 | 88.112 | 80.453 | +4.86% | +0.64% | 1.45x | 9.5 | 2026-12-06T09:26:44.391319+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ETH/USD | 1396.4 | 85.614 | 91.079 | +5.16% | +0.12% | 0.39x | 0.1 | 2026-12-06T09:26:44.391319+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | INJ/USD | 5.135 | 83.670 | 88.806 | +5.25% | +0.37% | 0.30x | 5.8 | 2026-12-06T09:26:44.391319+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | HYPE/USD | 60.47 | 82.618 | 74.085 | +2.96% | +0.20% | 1.75x | 3.3 | 2026-12-06T09:26:44.391319+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 7 | BCH/USD | 168.78 | 82.178 | 86.971 | +6.92% | +0.43% | 0.30x | 8.9 | 2026-12-06T09:26:44.391319+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0458542 | 80.836 | 76.244 | +3.06% | -0.19% | 1.55x | 0.4 | 2026-12-06T09:26:44.391319+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 9 | BNB/USD | 438.48 | 78.817 | 72.012 | +3.23% | -0.00% | 1.68x | 1.6 | 2026-12-06T09:26:44.391319+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 10 | SOL/USD | 58.91 | 78.297 | 83.364 | +4.17% | -0.03% | 0.51x | 1.7 | 2026-12-06T09:26:44.391319+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XBT/USD | 44013.6 | 74.583 | 71.026 | +2.29% | +0.32% | 1.19x | 0.0 | 2026-12-06T09:26:44.391319+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 12 | UNI/USD | 3.8448 | 68.665 | 70.310 | +2.67% | +0.01% | 0.83x | 6.8 | 2026-12-06T09:26:44.391319+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 91.079 | 1396.4 | +0.12% | 0.39x |
| 2 | INJ/USD | 88.806 | 5.135 | +0.37% | 0.30x |
| 3 | BCH/USD | 86.971 | 168.78 | +0.43% | 0.30x |
| 4 | SOL/USD | 83.364 | 58.91 | -0.03% | 0.51x |
| 5 | PEPE/USD | 80.453 | 3.152e-06 | +0.64% | 1.45x |
| 6 | DRV/USD | 78.664 | 0.3501 | +0.11% | 1.97x |
| 7 | XDG/USD | 76.244 | 0.0458542 | -0.19% | 1.55x |
| 8 | TAO/USD | 74.791 | 149.1432 | +0.27% | 2.24x |
| 9 | HYPE/USD | 74.085 | 60.47 | +0.20% | 1.75x |
| 10 | BNB/USD | 72.012 | 438.48 | -0.00% | 1.68x |
| 11 | XBT/USD | 71.026 | 44013.6 | +0.32% | 1.19x |
| 12 | UNI/USD | 70.310 | 3.8448 | +0.01% | 0.83x |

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

- Persisted scans: 3225; predictions: 29661; observations: 1955921.
- Matured sampled outcomes across 1/6/24/48h: 83114; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 509 (sampled only; not a success-rate estimate).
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

**Writer:** 47632953739 · **Generation:** 3225 · **Legacy run:** 47632953739
**Main quote time:** 2026-12-06T09:26:53.099909+00:00 · **Legacy report time:** 2026-12-06T09:27:30.727556+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DRV/USD ⭐ | 0.3501 | 88.91 | +0.11% | 1.97x | STRONG 89/100 | HIGH 60/100 | Watch |
| 2 | TAO/USD ⭐ | 149.1432 | 88.58 | +0.27% | 2.24x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PEPE/USD ⭐ | 3.152e-06 | 88.11 | +0.64% | 1.45x | STRONG 99/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD | 1396.4 | 85.61 | +0.12% | 0.39x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 5 | INJ/USD | 5.135 | 83.67 | +0.37% | 0.30x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 6 | HYPE/USD ⭐ | 60.47 | 82.62 | +0.20% | 1.75x | STRONG 86/100 | HIGH 55/100 | Watch |
| 7 | BCH/USD | 168.78 | 82.18 | +0.43% | 0.30x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 8 | XDG/USD | 0.0458542 | 80.84 | -0.19% | 1.55x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 9 | BNB/USD | 438.48 | 78.82 | -0.00% | 1.68x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 10 | SOL/USD | 58.91 | 78.30 | -0.03% | 0.51x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 11 | XBT/USD ⭐ | 44013.6 | 74.58 | +0.32% | 1.19x | STRONG 82/100 | HIGH 62/100 | Watch |
| 12 | UNI/USD | 3.8448 | 68.67 | +0.01% | 0.83x | MODERATE 54/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DRV/USD ⭐ | 0.3501 | 88.38 | +0.11% | 1.97x | 5968 | STRONG 89/100 | HIGH 60/100 | Watch |
| 2 | PEPE/USD ⭐ | 3.16e-06 | 86.46 | +0.64% | 1.45x | 10479 | STRONG 98/100 | HIGH 55/100 | Watch |
| 3 | HYPE/USD ⭐ | 60.53 | 85.78 | +0.20% | 1.75x | 48400 | STRONG 88/100 | HIGH 55/100 | Watch |
| 4 | TAO/USD ⭐ | 149.1553 | 84.65 | +0.27% | 2.24x | 18620 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD ⭐ | 44033.3 | 81.74 | +0.32% | 1.19x | 293319 | STRONG 86/100 | HIGH 62/100 | Watch |
| 6 | UAI/USD | 0.03176 | 72.70 | +0.06% | 1.15x | 8451 | MODERATE 56/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** DRV/USD, TAO/USD, PEPE/USD, HYPE/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
