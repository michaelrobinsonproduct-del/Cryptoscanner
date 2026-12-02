# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T09:23:29.796294+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46849846920
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** ad0fd99c94686f9daf3eefc09ecc6418a6a70fad (atomic ledger/results publication)
**Ledger generation:** 2709 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00954 | 87.315 | 80.458 | +10.67% | +1.59% | 0.89x | 10.5 | 2026-12-02T09:23:23.766762+00:00 | Not calibrated | MODERATE 69/100 | HIGH 68/100 | Watch | WATCH |
| 2 | ETH/USD | 1676.22 | 73.125 | 61.108 | +0.88% | -0.02% | 2.21x | 0.1 | 2026-12-02T09:23:23.766762+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | LINK/USD | 8.94394 | 71.077 | 56.322 | +0.43% | -0.05% | 2.83x | 1.7 | 2026-12-02T09:23:23.766762+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | CT/USD | 0.1479 | 68.299 | 66.068 | +9.96% | +0.20% | 1.12x | 20.3 | 2026-12-02T09:23:23.766762+00:00 | Not calibrated | MODERATE 59/100 | EXTREME 86/100 | Do nothing | WATCH |
| 5 | QNT/USD | 150.75 | 67.466 | 71.610 | +5.13% | +0.53% | 0.32x | 6.0 | 2026-12-02T09:23:23.766762+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SUI/USD | 0.6722 | 62.154 | 57.124 | +0.73% | +0.24% | 1.38x | 3.0 | 2026-12-02T09:23:23.766762+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XBT/USD | 59904 | 58.149 | 58.134 | +0.45% | -0.02% | 1.01x | 0.0 | 2026-12-02T09:23:23.766762+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 8 | SOL/USD | 72.68 | 56.040 | 56.922 | +0.37% | +0.01% | 0.90x | 1.4 | 2026-12-02T09:23:23.766762+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0594673 | 54.403 | 62.092 | +1.34% | +0.00% | 0.23x | 0.2 | 2026-12-02T09:23:23.766762+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TRX/USD | 0.292804 | 47.176 | 52.668 | +1.57% | +0.35% | 0.28x | 0.5 | 2026-12-02T09:23:23.766762+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TAO/USD | 182.4345 | 44.095 | 53.296 | +0.44% | +0.01% | 0.07x | 6.9 | 2026-12-02T09:23:23.766762+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ADA/USD | 0.149019 | 42.630 | 50.719 | +0.53% | +0.04% | 0.17x | 2.8 | 2026-12-02T09:23:23.766762+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 80.458 | 0.00954 | +1.59% | 0.89x |
| 2 | QNT/USD | 71.610 | 150.75 | +0.53% | 0.32x |
| 3 | CT/USD | 66.068 | 0.1479 | +0.20% | 1.12x |
| 4 | XDG/USD | 62.092 | 0.0594673 | +0.00% | 0.23x |
| 5 | ETH/USD | 61.108 | 1676.22 | -0.02% | 2.21x |
| 6 | XBT/USD | 58.134 | 59904 | -0.02% | 1.01x |
| 7 | SUI/USD | 57.124 | 0.6722 | +0.24% | 1.38x |
| 8 | SOL/USD | 56.922 | 72.68 | +0.01% | 0.90x |
| 9 | LINK/USD | 56.322 | 8.94394 | -0.05% | 2.83x |
| 10 | TAO/USD | 53.296 | 182.4345 | +0.01% | 0.07x |
| 11 | TRX/USD | 52.668 | 0.292804 | +0.35% | 0.28x |
| 12 | ADA/USD | 50.719 | 0.149019 | +0.04% | 0.17x |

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

- Persisted scans: 2709; predictions: 24605; observations: 1642535.
- Matured sampled outcomes across 1/6/24/48h: 67038; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 295 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46849846920 · **Generation:** 2709 · **Legacy run:** 46849846920
**Main quote time:** 2026-12-02T09:23:29.796294+00:00 · **Legacy report time:** 2026-12-02T09:24:43.553862+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00954 | 87.32 | +1.59% | 0.89x | MODERATE 69/100 | HIGH 68/100 | Watch |
| 2 | ETH/USD | 1676.22 | 73.13 | -0.02% | 2.21x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | LINK/USD | 8.94394 | 71.08 | -0.05% | 2.83x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | CT/USD ⭐ | 0.1479 | 68.30 | +0.20% | 1.12x | MODERATE 69/100 | EXTREME 86/100 | Do nothing |
| 5 | QNT/USD | 150.75 | 67.47 | +0.53% | 0.32x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 6 | SUI/USD ⭐ | 0.6722 | 62.15 | +0.24% | 1.38x | STRONG 86/100 | HIGH 55/100 | Watch |
| 7 | XBT/USD | 59904 | 58.15 | -0.02% | 1.01x | WEAK 39/100 | HIGH 68/100 | Watch |
| 8 | SOL/USD | 72.68 | 56.04 | +0.01% | 0.90x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 9 | XDG/USD | 0.0594673 | 54.40 | +0.00% | 0.23x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 10 | TRX/USD | 0.292804 | 47.18 | +0.35% | 0.28x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 11 | TAO/USD | 182.4345 | 44.10 | +0.01% | 0.07x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |
| 12 | ADA/USD | 0.149019 | 42.63 | +0.04% | 0.17x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CT/USD ⭐ | 0.1474 | 64.93 | +0.20% | 1.12x | 1812 | MODERATE 67/100 | EXTREME 86/100 | Do nothing |
| 2 | SUI/USD ⭐ | 0.6722 | 59.14 | +0.24% | 1.38x | 5194 | STRONG 85/100 | HIGH 55/100 | Watch |

**Same-run overlap:** CT/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
