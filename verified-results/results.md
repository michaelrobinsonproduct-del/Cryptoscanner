# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T03:18:56.755039+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46345278635
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 14bdbc796dd626ed616cff3ae42c1e4ee02b65b9 (atomic ledger/results publication)
**Ledger generation:** 2390 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 67.37 | 89.775 | 70.090 | +2.26% | +0.94% | 3.88x | 1.5 | 2026-11-30T03:18:48.232392+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PEPE/USD | 3.55e-06 | 75.058 | 62.069 | +2.28% | +0.40% | 2.10x | 2.8 | 2026-11-30T03:18:48.232392+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XBT/USD | 60394.7 | 70.449 | 60.137 | +0.74% | +0.14% | 1.96x | 0.0 | 2026-11-30T03:18:48.232392+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SOL/USD | 72.05 | 66.546 | 61.471 | +1.02% | +0.43% | 1.29x | 1.4 | 2026-11-30T03:18:48.232392+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ETH/USD | 1672.74 | 66.230 | 62.282 | +1.10% | +0.27% | 1.26x | 0.8 | 2026-11-30T03:18:48.232392+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ZEC/USD | 771.05 | 65.759 | 71.390 | +2.75% | +0.39% | 0.24x | 5.7 | 2026-11-30T03:18:48.232392+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | AVAX/USD | 6.461 | 64.910 | 48.045 | +1.17% | +0.37% | 5.78x | 3.1 | 2026-11-30T03:18:48.232392+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.9918 | 59.117 | 61.593 | +1.28% | +0.30% | 0.60x | 4.7 | 2026-11-30T03:18:48.232392+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XRP/USD | 0.94336 | 57.630 | 59.135 | +0.60% | +0.14% | 0.78x | 0.1 | 2026-11-30T03:18:48.232392+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 10 | ZAMA/USD | 0.05465 | 55.773 | 65.246 | +5.38% | -0.65% | 0.38x | 7.3 | 2026-11-30T03:18:48.232392+00:00 | Not calibrated | WEAK 33/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | XLM/USD | 0.122782 | 53.570 | 51.143 | +0.63% | +0.31% | 1.09x | 0.1 | 2026-11-30T03:18:48.232392+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 12 | TAO/USD | 186.4248 | 51.793 | 57.025 | +0.63% | +0.21% | 0.37x | 4.8 | 2026-11-30T03:18:48.232392+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 71.390 | 771.05 | +0.39% | 0.24x |
| 2 | HYPE/USD | 70.090 | 67.37 | +0.94% | 3.88x |
| 3 | ZAMA/USD | 65.246 | 0.05465 | -0.65% | 0.38x |
| 4 | ETH/USD | 62.282 | 1672.74 | +0.27% | 1.26x |
| 5 | PEPE/USD | 62.069 | 3.55e-06 | +0.40% | 2.10x |
| 6 | NEAR/USD | 61.593 | 2.9918 | +0.30% | 0.60x |
| 7 | SOL/USD | 61.471 | 72.05 | +0.43% | 1.29x |
| 8 | XBT/USD | 60.137 | 60394.7 | +0.14% | 1.96x |
| 9 | XRP/USD | 59.135 | 0.94336 | +0.14% | 0.78x |
| 10 | TAO/USD | 57.025 | 186.4248 | +0.21% | 0.37x |
| 11 | XLM/USD | 51.143 | 0.122782 | +0.31% | 1.09x |
| 12 | AVAX/USD | 48.045 | 6.461 | +0.37% | 5.78x |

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

- Persisted scans: 2390; predictions: 21029; observations: 1447924.
- Matured sampled outcomes across 1/6/24/48h: 54002; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46345278635 · **Generation:** 2390 · **Legacy run:** 46345278635
**Main quote time:** 2026-11-30T03:18:56.755039+00:00 · **Legacy report time:** 2026-11-30T03:20:01.568831+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 67.37 | 89.77 | +0.94% | 3.88x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 3.55e-06 | 75.06 | +0.40% | 2.10x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 60394.7 | 70.45 | +0.14% | 1.96x | STRONG 80/100 | HIGH 55/100 | Watch |
| 4 | SOL/USD ⭐ | 72.05 | 66.55 | +0.43% | 1.29x | STRONG 78/100 | HIGH 55/100 | Watch |
| 5 | ETH/USD ⭐ | 1672.74 | 66.23 | +0.27% | 1.26x | STRONG 78/100 | HIGH 55/100 | Watch |
| 6 | ZEC/USD | 771.05 | 65.76 | +0.39% | 0.24x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 7 | AVAX/USD | 6.461 | 64.91 | +0.37% | 5.78x | STRONG 87/100 | HIGH 55/100 | Watch |
| 8 | NEAR/USD | 2.9918 | 59.12 | +0.30% | 0.60x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 9 | XRP/USD | 0.94336 | 57.63 | +0.14% | 0.78x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 10 | ZAMA/USD | 0.05465 | 55.77 | -0.65% | 0.38x | WEAK 33/100 | EXTREME 88/100 | Do nothing |
| 11 | XLM/USD ⭐ | 0.122782 | 53.57 | +0.31% | 1.09x | STRONG 72/100 | HIGH 62/100 | Watch |
| 12 | TAO/USD | 186.4248 | 51.79 | +0.21% | 0.37x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 67.52 | 89.72 | +0.94% | 3.88x | 22277 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 3.555e-06 | 76.54 | +0.40% | 2.10x | 8469 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1672.71 | 66.91 | +0.27% | 1.26x | 41663 | STRONG 78/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD ⭐ | 60399.4 | 65.15 | +0.14% | 1.96x | 148217 | STRONG 78/100 | HIGH 55/100 | Watch |
| 5 | SOL/USD ⭐ | 72.04 | 63.80 | +0.43% | 1.29x | 38592 | STRONG 77/100 | HIGH 55/100 | Watch |
| 6 | ENA/USD | 0.1017 | 57.97 | +0.79% | 1.23x | 2522 | MODERATE 64/100 | HIGH 62/100 | Watch |
| 7 | XLM/USD ⭐ | 0.122827 | 56.26 | +0.38% | 1.13x | 8607 | STRONG 73/100 | HIGH 62/100 | Watch |

**Same-run overlap:** HYPE/USD, PEPE/USD, XBT/USD, SOL/USD, ETH/USD, XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
