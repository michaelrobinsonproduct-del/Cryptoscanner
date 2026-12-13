# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T14:05:37.903287+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49118590067
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8befff35b5073ddd8cfc15df21d182aa8b7c6d37 (atomic ledger/results publication)
**Ledger generation:** 4011 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.5188 | 80.150 | 66.319 | +1.84% | -0.23% | 4.00x | 3.2 | 2026-12-13T14:05:31.762646+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ETH/USD | 1479.62 | 79.654 | 65.585 | +1.52% | -0.19% | 4.01x | 0.1 | 2026-12-13T14:05:31.762646+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PIEVERSE/USD | 4.7097 | 77.256 | 63.294 | +10.34% | -0.21% | 4.98x | 29.5 | 2026-12-13T14:05:31.762646+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 4 | HYPE/USD | 61.16 | 73.597 | 75.443 | +3.15% | -0.46% | 1.04x | 3.3 | 2026-12-13T14:05:31.762646+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XBT/USD | 47800.6 | 70.948 | 57.900 | +0.42% | -0.39% | 5.09x | 0.0 | 2026-12-13T14:05:31.762646+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.646e-06 | 70.398 | 57.582 | +3.14% | -0.44% | 9.77x | 2.7 | 2026-12-13T14:05:31.762646+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 7 | UNI/USD | 3.9337 | 63.563 | 63.460 | +3.89% | -0.30% | 1.16x | 7.4 | 2026-12-13T14:05:31.762646+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 8 | LIGHTER/USD | 2.118 | 62.714 | 68.293 | +6.38% | -0.84% | 0.86x | 18.9 | 2026-12-13T14:05:31.762646+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 9 | SOL/USD | 57.32 | 62.413 | 56.948 | +0.40% | -0.38% | 1.74x | 1.7 | 2026-12-13T14:05:31.762646+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 10 | ZEC/USD | 724.83 | 60.179 | 63.696 | +1.52% | +0.00% | 0.65x | 3.9 | 2026-12-13T14:05:31.762646+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | HBAR/USD | 0.04772 | 58.553 | 44.599 | +1.84% | -0.21% | 2.83x | 2.1 | 2026-12-13T14:05:31.762646+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 12 | XLM/USD | 0.12525 | 57.130 | 54.710 | +1.90% | +0.01% | 1.24x | 1.3 | 2026-12-13T14:05:31.762646+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 75.443 | 61.16 | -0.46% | 1.04x |
| 2 | LIGHTER/USD | 68.293 | 2.118 | -0.84% | 0.86x |
| 3 | NEAR/USD | 66.319 | 2.5188 | -0.23% | 4.00x |
| 4 | ETH/USD | 65.585 | 1479.62 | -0.19% | 4.01x |
| 5 | ZEC/USD | 63.696 | 724.83 | +0.00% | 0.65x |
| 6 | UNI/USD | 63.460 | 3.9337 | -0.30% | 1.16x |
| 7 | PIEVERSE/USD | 63.294 | 4.7097 | -0.21% | 4.98x |
| 8 | XBT/USD | 57.900 | 47800.6 | -0.39% | 5.09x |
| 9 | PEPE/USD | 57.582 | 3.646e-06 | -0.44% | 9.77x |
| 10 | SOL/USD | 56.948 | 57.32 | -0.38% | 1.74x |
| 11 | XLM/USD | 54.710 | 0.12525 | +0.01% | 1.24x |
| 12 | HBAR/USD | 44.599 | 0.04772 | -0.21% | 2.83x |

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

- Persisted scans: 4011; predictions: 38360; observations: 2426978.
- Matured sampled outcomes across 1/6/24/48h: 112555; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 952 (sampled only; not a success-rate estimate).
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

**Writer:** 49118590067 · **Generation:** 4011 · **Legacy run:** 49118590067
**Main quote time:** 2026-12-13T14:05:37.903287+00:00 · **Legacy report time:** 2026-12-13T14:06:22.397401+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.5188 | 80.15 | -0.23% | 4.00x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | ETH/USD | 1479.62 | 79.65 | -0.19% | 4.01x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | PIEVERSE/USD | 4.7097 | 77.26 | -0.21% | 4.98x | MODERATE 59/100 | VERY_HIGH 78/100 | Watch |
| 4 | HYPE/USD | 61.16 | 73.60 | -0.46% | 1.04x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 5 | XBT/USD | 47800.6 | 70.95 | -0.39% | 5.09x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 6 | PEPE/USD | 3.646e-06 | 70.40 | -0.44% | 9.77x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 7 | UNI/USD | 3.9337 | 63.56 | -0.30% | 1.16x | WEAK 42/100 | HIGH 68/100 | Watch |
| 8 | LIGHTER/USD | 2.118 | 62.71 | -0.84% | 0.86x | WEAK 31/100 | VERY_HIGH 79/100 | Do nothing |
| 9 | SOL/USD | 57.32 | 62.41 | -0.38% | 1.74x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 10 | ZEC/USD | 724.83 | 60.18 | +0.00% | 0.65x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 11 | HBAR/USD | 0.04772 | 58.55 | -0.21% | 2.83x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 12 | XLM/USD | 0.12525 | 57.13 | +0.01% | 1.24x | MODERATE 54/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.039 | 80.56 | +2.44% | 1.08x | 3163 | MODERATE 65/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
