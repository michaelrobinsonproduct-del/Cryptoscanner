# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T01:57:31.063804+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49442263534
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 06eef2f471877933e47f4a06faaaedd204bafd3c (atomic ledger/results publication)
**Ledger generation:** 4188 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 39.76 | 68.882 | 55.136 | +0.38% | -0.25% | 2.68x | 5.0 | 2026-12-15T01:57:26.958264+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 2 | QNT/USD | 113.27 | 68.638 | 43.128 | +1.87% | +2.10% | 47.37x | 24.7 | 2026-12-15T01:57:26.958264+00:00 | Not calibrated | STRONG 79/100 | HIGH 67/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09224 | 67.343 | 50.657 | +1.36% | +0.34% | 4.54x | 8.7 | 2026-12-15T01:57:26.958264+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ETH/USD | 1388.54 | 64.567 | 57.232 | +0.36% | -0.13% | 1.80x | 0.6 | 2026-12-15T01:57:26.958264+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XRP/USD | 0.74827 | 59.661 | 57.313 | +0.39% | -0.03% | 1.25x | 0.8 | 2026-12-15T01:57:26.958264+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 6 | FIGHT/USD | 0.04259 | 52.448 | 43.722 | +3.52% | +1.19% | 1.28x | 30.5 | 2026-12-15T01:57:26.958264+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | CAP/USD | 0.129506 | 36.653 | 42.044 | +0.84% | -0.10% | 0.51x | 3.2 | 2026-12-15T01:57:26.958264+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | PEARL/USD | 1.4613 | 34.209 | 29.538 | +0.48% | +0.43% | 1.25x | 17.8 | 2026-12-15T01:57:26.958264+00:00 | Not calibrated | MODERATE 47/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XRP/USD | 57.313 | 0.74827 | -0.03% | 1.25x |
| 2 | ETH/USD | 57.232 | 1388.54 | -0.13% | 1.80x |
| 3 | LTC/USD | 55.136 | 39.76 | -0.25% | 2.68x |
| 4 | ALGO/USD | 50.657 | 0.09224 | +0.34% | 4.54x |
| 5 | FIGHT/USD | 43.722 | 0.04259 | +1.19% | 1.28x |
| 6 | QNT/USD | 43.128 | 113.27 | +2.10% | 47.37x |
| 7 | CAP/USD | 42.044 | 0.129506 | -0.10% | 0.51x |
| 8 | PEARL/USD | 29.538 | 1.4613 | +0.43% | 1.25x |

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

- Persisted scans: 4188; predictions: 40226; observations: 2533522.
- Matured sampled outcomes across 1/6/24/48h: 120077; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 977 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49442263534 · **Generation:** 4188 · **Legacy run:** 49442263534
**Main quote time:** 2026-12-15T01:57:31.063804+00:00 · **Legacy report time:** 2026-12-15T01:57:53.180074+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 39.76 | 68.88 | -0.25% | 2.68x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 2 | QNT/USD ⭐ | 113.27 | 68.64 | +2.10% | 47.37x | STRONG 89/100 | HIGH 67/100 | Consider small entry |
| 3 | ALGO/USD ⭐ | 0.09224 | 67.34 | +0.34% | 4.54x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD | 1388.54 | 64.57 | -0.13% | 1.80x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 5 | XRP/USD | 0.74827 | 59.66 | -0.03% | 1.25x | WEAK 40/100 | HIGH 68/100 | Watch |
| 6 | FIGHT/USD ⭐ | 0.04259 | 52.45 | +1.19% | 1.28x | MODERATE 61/100 | VERY_HIGH 72/100 | Watch |
| 7 | CAP/USD | 0.129506 | 36.65 | -0.10% | 0.51x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | PEARL/USD ⭐ | 1.4613 | 34.21 | +0.43% | 1.25x | MODERATE 57/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD ⭐ | 0.04278 | 76.96 | +1.19% | 1.28x | 2624 | STRONG 78/100 | HIGH 66/100 | Watch |
| 2 | QNT/USD ⭐ | 113.56 | 69.36 | +2.10% | 47.37x | 5502 | STRONG 95/100 | HIGH 61/100 | Consider small entry |
| 3 | ALGO/USD ⭐ | 0.09221 | 56.25 | +0.34% | 4.54x | 6986 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 4 | PEARL/USD ⭐ | 1.4613 | 33.12 | +0.43% | 1.25x | 6196 | MODERATE 57/100 | HIGH 66/100 | Watch |

**Same-run overlap:** QNT/USD, ALGO/USD, FIGHT/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
