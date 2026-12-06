# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T07:56:21.939926+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47625153125
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 2a9b5300be615bdd907a21f346e77f254c6f8a2f (atomic ledger/results publication)
**Ledger generation:** 3216 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 271.57 | 113.675 | 95.578 | +9.71% | +1.34% | 2.14x | 8.8 | 2026-12-06T07:56:15.526166+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1397.4 | 88.587 | 90.783 | +5.23% | +0.07% | 0.74x | 1.7 | 2026-12-06T07:56:15.526166+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | SOL/USD | 59.05 | 87.165 | 85.099 | +4.42% | +0.29% | 1.06x | 1.7 | 2026-12-06T07:56:15.526166+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XBT/USD | 43848.1 | 83.048 | 68.334 | +1.91% | -0.06% | 3.14x | 0.0 | 2026-12-06T07:56:15.526166+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 5 | DRV/USD | 0.3487 | 82.030 | 77.071 | +5.80% | +0.00% | 1.50x | 0.6 | 2026-12-06T07:56:15.526166+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0460499 | 79.622 | 77.292 | +3.50% | +0.10% | 1.18x | 4.5 | 2026-12-06T07:56:15.526166+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 7 | TAO/USD | 148.6861 | 75.791 | 76.108 | +3.16% | +0.06% | 0.94x | 2.1 | 2026-12-06T07:56:15.526166+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 8 | HYPE/USD | 60.24 | 74.299 | 71.338 | +2.57% | -0.45% | 1.52x | 3.3 | 2026-12-06T07:56:15.526166+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 9 | UNI/USD | 3.8483 | 73.060 | 71.878 | +2.76% | +0.16% | 1.04x | 4.9 | 2026-12-06T07:56:15.526166+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 10 | TRX/USD | 0.258666 | 70.552 | 59.447 | +1.54% | +0.10% | 2.06x | 1.2 | 2026-12-06T07:56:15.526166+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.128e-06 | 69.071 | 78.487 | +4.06% | -0.73% | 0.42x | 3.2 | 2026-12-06T07:56:15.526166+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | BNB/USD | 438.09 | 66.863 | 71.543 | +3.14% | +0.05% | 0.51x | 1.8 | 2026-12-06T07:56:15.526166+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 95.578 | 271.57 | +1.34% | 2.14x |
| 2 | ETH/USD | 90.783 | 1397.4 | +0.07% | 0.74x |
| 3 | SOL/USD | 85.099 | 59.05 | +0.29% | 1.06x |
| 4 | PEPE/USD | 78.487 | 3.128e-06 | -0.73% | 0.42x |
| 5 | XDG/USD | 77.292 | 0.0460499 | +0.10% | 1.18x |
| 6 | DRV/USD | 77.071 | 0.3487 | +0.00% | 1.50x |
| 7 | TAO/USD | 76.108 | 148.6861 | +0.06% | 0.94x |
| 8 | UNI/USD | 71.878 | 3.8483 | +0.16% | 1.04x |
| 9 | BNB/USD | 71.543 | 438.09 | +0.05% | 0.51x |
| 10 | HYPE/USD | 71.338 | 60.24 | -0.45% | 1.52x |
| 11 | XBT/USD | 68.334 | 43848.1 | -0.06% | 3.14x |
| 12 | TRX/USD | 59.447 | 0.258666 | +0.10% | 2.06x |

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

- Persisted scans: 3216; predictions: 29553; observations: 1950458.
- Matured sampled outcomes across 1/6/24/48h: 82796; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 500 (sampled only; not a success-rate estimate).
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

**Writer:** 47625153125 · **Generation:** 3216 · **Legacy run:** 47625153125
**Main quote time:** 2026-12-06T07:56:21.939926+00:00 · **Legacy report time:** 2026-12-06T07:56:50.567131+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 271.57 | 113.68 | +1.34% | 2.14x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD | 1397.4 | 88.59 | +0.07% | 0.74x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 3 | SOL/USD ⭐ | 59.05 | 87.17 | +0.29% | 1.06x | STRONG 89/100 | HIGH 62/100 | Watch |
| 4 | XBT/USD | 43848.1 | 83.05 | -0.06% | 3.14x | STRONG 72/100 | HIGH 61/100 | Watch |
| 5 | DRV/USD | 0.3487 | 82.03 | +0.00% | 1.50x | STRONG 76/100 | HIGH 55/100 | Watch |
| 6 | XDG/USD ⭐ | 0.0460499 | 79.62 | +0.10% | 1.18x | STRONG 75/100 | HIGH 62/100 | Watch |
| 7 | TAO/USD | 148.6861 | 75.79 | +0.06% | 0.94x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 8 | HYPE/USD | 60.24 | 74.30 | -0.45% | 1.52x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 9 | UNI/USD ⭐ | 3.8483 | 73.06 | +0.16% | 1.04x | STRONG 72/100 | HIGH 62/100 | Watch |
| 10 | TRX/USD | 0.258666 | 70.55 | +0.10% | 2.06x | STRONG 80/100 | HIGH 55/100 | Watch |
| 11 | PEPE/USD | 3.128e-06 | 69.07 | -0.73% | 0.42x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 12 | BNB/USD | 438.09 | 66.86 | +0.05% | 0.51x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0460499 | 94.69 | +0.10% | 1.18x | 25325 | STRONG 82/100 | HIGH 62/100 | Watch |
| 2 | SOL/USD ⭐ | 59.11 | 94.35 | +0.29% | 1.06x | 76838 | STRONG 92/100 | HIGH 62/100 | Watch |
| 3 | XMR/USD ⭐ | 271.54 | 93.85 | +1.34% | 2.14x | 14290 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | STRK/USD | 0.06538 | 79.05 | +1.37% | 1.75x | 29920 | STRONG 70/100 | HIGH 67/100 | Watch |
| 5 | UNI/USD ⭐ | 3.848 | 73.75 | +0.16% | 1.04x | 20845 | STRONG 72/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XMR/USD, SOL/USD, XDG/USD, UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
