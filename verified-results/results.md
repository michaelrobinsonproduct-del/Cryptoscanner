# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T20:43:56.426013+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52608301437
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9d2b901cd7bd13ffc2c3504e4855148557d62fc9 (atomic ledger/results publication)
**Ledger generation:** 5849 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 849.13 | 96.253 | 81.913 | +3.93% | -0.13% | 3.22x | 1.2 | 2026-12-29T20:43:47.625284+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.11266 | 85.053 | 91.618 | +5.67% | +0.00% | 0.34x | 6.2 | 2026-12-29T20:43:47.625284+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | STRK/USD | 0.05868 | 82.414 | 87.088 | +7.67% | -0.07% | 0.57x | 8.5 | 2026-12-29T20:43:47.625284+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.4457 | 81.413 | 78.785 | +6.46% | +0.33% | 1.10x | 6.3 | 2026-12-29T20:43:47.625284+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.2436 | 75.973 | 63.746 | +1.70% | -0.55% | 3.62x | 6.2 | 2026-12-29T20:43:47.625284+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 6 | WIF/USD | 0.1143 | 63.214 | 57.910 | +4.48% | -0.09% | 1.57x | 8.7 | 2026-12-29T20:43:47.625284+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | ZRX/USD | 0.06474 | 59.303 | 65.312 | +6.74% | -0.84% | 0.82x | 24.7 | 2026-12-29T20:43:47.625284+00:00 | Not calibrated | WEAK 25/100 | EXTREME 85/100 | Do nothing | WATCH |
| 8 | GENIUS/USD | 0.2092 | 56.977 | 64.124 | +10.51% | -0.29% | 0.43x | 23.9 | 2026-12-29T20:43:47.625284+00:00 | Not calibrated | WEAK 23/100 | EXTREME 100/100 | Do nothing | WATCH |
| 9 | TRX/USD | 0.286482 | 56.410 | 41.699 | +0.77% | -0.06% | 2.74x | 1.4 | 2026-12-29T20:43:47.625284+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 10 | CAP/USD | 0.103809 | 48.005 | 55.707 | +4.03% | +0.06% | 0.20x | 10.9 | 2026-12-29T20:43:47.625284+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | ZAMA/USD | 0.02968 | 42.331 | 47.421 | +2.56% | -0.27% | 0.63x | 3.4 | 2026-12-29T20:43:47.625284+00:00 | Not calibrated | WEAK 26/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | ANTS/USD | 0.4585 | 34.219 | 34.122 | +1.08% | -1.61% | 1.82x | 8.7 | 2026-12-29T20:43:47.625284+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 77/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 91.618 | 0.11266 | +0.00% | 0.34x |
| 2 | STRK/USD | 87.088 | 0.05868 | -0.07% | 0.57x |
| 3 | ZEC/USD | 81.913 | 849.13 | -0.13% | 3.22x |
| 4 | PEARL/USD | 78.785 | 1.4457 | +0.33% | 1.10x |
| 5 | ZRX/USD | 65.312 | 0.06474 | -0.84% | 0.82x |
| 6 | GENIUS/USD | 64.124 | 0.2092 | -0.29% | 0.43x |
| 7 | NEAR/USD | 63.746 | 2.2436 | -0.55% | 3.62x |
| 8 | WIF/USD | 57.910 | 0.1143 | -0.09% | 1.57x |
| 9 | CAP/USD | 55.707 | 0.103809 | +0.06% | 0.20x |
| 10 | ZAMA/USD | 47.421 | 0.02968 | -0.27% | 0.63x |
| 11 | TRX/USD | 41.699 | 0.286482 | -0.06% | 2.74x |
| 12 | ANTS/USD | 34.122 | 0.4585 | -1.61% | 1.82x |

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

- Persisted scans: 5849; predictions: 56255; observations: 3532246.
- Matured sampled outcomes across 1/6/24/48h: 171298; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1152 (sampled only; not a success-rate estimate).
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

**Writer:** 52608301437 · **Generation:** 5849 · **Legacy run:** 52608301437
**Main quote time:** 2026-12-29T20:43:56.426013+00:00 · **Legacy report time:** 2026-12-29T20:44:33.374953+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 849.13 | 96.25 | -0.13% | 3.22x | STRONG 78/100 | HIGH 61/100 | Watch |
| 2 | ALGO/USD | 0.11266 | 85.05 | +0.00% | 0.34x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 3 | STRK/USD | 0.05868 | 82.41 | -0.07% | 0.57x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 4 | PEARL/USD ⭐ | 1.4457 | 81.41 | +0.33% | 1.10x | STRONG 86/100 | HIGH 62/100 | Watch |
| 5 | NEAR/USD | 2.2436 | 75.97 | -0.55% | 3.62x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 6 | WIF/USD | 0.1143 | 63.21 | -0.09% | 1.57x | MODERATE 52/100 | VERY_HIGH 73/100 | Watch |
| 7 | ZRX/USD | 0.06474 | 59.30 | -0.84% | 0.82x | WEAK 25/100 | EXTREME 85/100 | Do nothing |
| 8 | GENIUS/USD | 0.2092 | 56.98 | -0.29% | 0.43x | WEAK 23/100 | EXTREME 100/100 | Do nothing |
| 9 | TRX/USD | 0.286482 | 56.41 | -0.06% | 2.74x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 10 | CAP/USD | 0.103809 | 48.00 | +0.06% | 0.20x | WEAK 39/100 | VERY_HIGH 81/100 | Watch |
| 11 | ZAMA/USD | 0.02968 | 42.33 | -0.27% | 0.63x | WEAK 26/100 | EXTREME 88/100 | Do nothing |
| 12 | ANTS/USD | 0.4585 | 34.22 | -1.61% | 1.82x | WEAK 37/100 | VERY_HIGH 77/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.4379 | 79.39 | +0.33% | 1.10x | 12868 | STRONG 85/100 | HIGH 62/100 | Watch |
| 2 | RIVER/USD | 1.6183 | 76.45 | +1.25% | 1.18x | 3633 | MODERATE 63/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
