# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T13:08:34.156030+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46265533961
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 9125bc904f5a3b5b85677bac52525129c4ec10b8 (atomic ledger/results publication)
**Ledger generation:** 2304 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MELANIA/USD | 0.0484 | 91.254 | 54.924 | +9.01% | +4.48% | 2.39x | 41.8 | 2026-11-29T13:08:26.524533+00:00 | Not calibrated | STRONG 86/100 | EXTREME 99/100 | Do nothing | WATCH |
| 2 | NIGHT/USD | 0.05362 | 67.169 | 64.960 | +1.82% | +0.30% | 1.07x | 5.6 | 2026-11-29T13:08:26.524533+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 3 | HYPE/USD | 62.95 | 55.835 | 56.772 | +0.37% | -0.02% | 0.91x | 1.6 | 2026-11-29T13:08:26.524533+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 4 | LINK/USD | 9.15268 | 55.578 | 52.124 | +1.25% | -0.05% | 1.37x | 2.6 | 2026-11-29T13:08:26.524533+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SENT/USD | 0.025413 | 44.217 | 34.392 | +0.80% | -1.04% | 3.05x | 4.7 | 2026-11-29T13:08:26.524533+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 6 | SYRUP/USD | 0.06609 | 36.767 | 32.095 | +1.01% | +0.24% | 1.35x | 12.1 | 2026-11-29T13:08:26.524533+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | TIA/USD | 0.3279 | 33.507 | 34.028 | +0.61% | +0.40% | 0.75x | 3.1 | 2026-11-29T13:08:26.524533+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.39e-06 | 33.327 | 41.500 | +0.41% | -0.06% | 0.21x | 11.8 | 2026-11-29T13:08:26.524533+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 64.960 | 0.05362 | +0.30% | 1.07x |
| 2 | HYPE/USD | 56.772 | 62.95 | -0.02% | 0.91x |
| 3 | MELANIA/USD | 54.924 | 0.0484 | +4.48% | 2.39x |
| 4 | LINK/USD | 52.124 | 9.15268 | -0.05% | 1.37x |
| 5 | PEPE/USD | 41.500 | 3.39e-06 | -0.06% | 0.21x |
| 6 | SENT/USD | 34.392 | 0.025413 | -1.04% | 3.05x |
| 7 | TIA/USD | 34.028 | 0.3279 | +0.40% | 0.75x |
| 8 | SYRUP/USD | 32.095 | 0.06609 | +0.24% | 1.35x |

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

- Persisted scans: 2304; predictions: 20063; observations: 1395550.
- Matured sampled outcomes across 1/6/24/48h: 50880; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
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

**Writer:** 46265533961 · **Generation:** 2304 · **Legacy run:** 46265533961
**Main quote time:** 2026-11-29T13:08:34.156030+00:00 · **Legacy report time:** 2026-11-29T13:09:16.633217+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MELANIA/USD | 0.0484 | 91.25 | +4.48% | 2.39x | STRONG 86/100 | EXTREME 99/100 | Do nothing |
| 2 | NIGHT/USD ⭐ | 0.05362 | 67.17 | +0.30% | 1.07x | STRONG 79/100 | HIGH 62/100 | Watch |
| 3 | HYPE/USD | 62.95 | 55.83 | -0.02% | 0.91x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 4 | LINK/USD | 9.15268 | 55.58 | -0.05% | 1.37x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 5 | SENT/USD | 0.025413 | 44.22 | -1.04% | 3.05x | MODERATE 52/100 | VERY_HIGH 77/100 | Watch |
| 6 | SYRUP/USD ⭐ | 0.06609 | 36.77 | +0.24% | 1.35x | MODERATE 68/100 | VERY_HIGH 73/100 | Watch |
| 7 | TIA/USD | 0.3279 | 33.51 | +0.40% | 0.75x | MODERATE 47/100 | VERY_HIGH 82/100 | Watch |
| 8 | PEPE/USD | 3.39e-06 | 33.33 | -0.06% | 0.21x | WEAK 17/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05357 | 70.18 | +0.30% | 1.07x | 21887 | STRONG 80/100 | HIGH 62/100 | Watch |
| 2 | SYRUP/USD ⭐ | 0.06609 | 31.58 | +0.24% | 1.35x | 2004 | MODERATE 66/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** NIGHT/USD, SYRUP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
