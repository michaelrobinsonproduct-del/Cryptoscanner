# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T01:32:06.099923+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47729369458
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** ab52c086a89192c585af8c4369a3057532442adf (atomic ledger/results publication)
**Ledger generation:** 3323 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XPL/USD | 0.02365 | 62.426 | 37.068 | +0.98% | +2.07% | 4.37x | 8.4 | 2026-12-07T01:31:59.202330+00:00 | Not calibrated | STRONG 86/100 | HIGH 60/100 | Watch | WATCH |
| 2 | LTC/USD | 35.12 | 59.585 | 61.035 | +1.27% | +0.74% | 0.48x | 5.7 | 2026-12-07T01:31:59.202330+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.554e-06 | 57.769 | 61.159 | +1.28% | +0.51% | 0.41x | 5.6 | 2026-12-07T01:31:59.202330+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XMR/USD | 299.84 | 55.107 | 52.941 | +0.54% | +0.11% | 1.16x | 11.7 | 2026-12-07T01:31:59.202330+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 5 | DCR/USD | 9.423 | 47.370 | 29.755 | +0.28% | +0.52% | 7.35x | 6.4 | 2026-12-07T01:31:59.202330+00:00 | Not calibrated | STRONG 79/100 | HIGH 67/100 | Watch | WATCH |
| 6 | AERO/USD | 0.3271 | 47.133 | 31.520 | +0.49% | +0.12% | 3.76x | 12.2 | 2026-12-07T01:31:59.202330+00:00 | Not calibrated | MODERATE 64/100 | HIGH 66/100 | Watch | WATCH |
| 7 | ICNT/USD | 0.2799 | 44.365 | 29.190 | +1.67% | +0.58% | 2.23x | 32.1 | 2026-12-07T01:31:59.202330+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | W/USD | 0.007982 | 43.396 | 20.924 | +0.64% | +1.49% | 3.74x | 30.0 | 2026-12-07T01:31:59.202330+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 9 | CAP/USD | 0.085633 | 27.724 | 33.207 | +0.76% | -0.31% | 0.60x | 6.1 | 2026-12-07T01:31:59.202330+00:00 | Not calibrated | WEAK 19/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 61.159 | 3.554e-06 | +0.51% | 0.41x |
| 2 | LTC/USD | 61.035 | 35.12 | +0.74% | 0.48x |
| 3 | XMR/USD | 52.941 | 299.84 | +0.11% | 1.16x |
| 4 | XPL/USD | 37.068 | 0.02365 | +2.07% | 4.37x |
| 5 | CAP/USD | 33.207 | 0.085633 | -0.31% | 0.60x |
| 6 | AERO/USD | 31.520 | 0.3271 | +0.12% | 3.76x |
| 7 | DCR/USD | 29.755 | 9.423 | +0.52% | 7.35x |
| 8 | ICNT/USD | 29.190 | 0.2799 | +0.58% | 2.23x |
| 9 | W/USD | 20.924 | 0.007982 | +1.49% | 3.74x |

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

- Persisted scans: 3323; predictions: 30809; observations: 2015448.
- Matured sampled outcomes across 1/6/24/48h: 86914; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 596 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47729369458 · **Generation:** 3323 · **Legacy run:** 47729369458
**Main quote time:** 2026-12-07T01:32:06.099923+00:00 · **Legacy report time:** 2026-12-07T01:32:33.701351+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XPL/USD ⭐ | 0.02365 | 62.43 | +2.07% | 4.37x | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 2 | LTC/USD | 35.12 | 59.58 | +0.74% | 0.48x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 3 | PEPE/USD | 3.554e-06 | 57.77 | +0.51% | 0.41x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 4 | XMR/USD ⭐ | 299.84 | 55.11 | +0.11% | 1.16x | MODERATE 58/100 | HIGH 68/100 | Watch |
| 5 | DCR/USD | 9.423 | 47.37 | +0.52% | 7.35x | STRONG 79/100 | HIGH 67/100 | Watch |
| 6 | AERO/USD ⭐ | 0.3271 | 47.13 | +0.12% | 3.76x | STRONG 74/100 | HIGH 66/100 | Watch |
| 7 | ICNT/USD ⭐ | 0.2799 | 44.37 | +0.58% | 2.23x | STRONG 77/100 | VERY_HIGH 72/100 | Watch |
| 8 | W/USD | 0.007982 | 43.40 | +1.49% | 3.74x | MODERATE 67/100 | VERY_HIGH 79/100 | Watch |
| 9 | CAP/USD | 0.085633 | 27.72 | -0.31% | 0.60x | WEAK 19/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XPL/USD ⭐ | 0.02378 | 63.91 | +2.07% | 4.37x | 6025 | STRONG 97/100 | HIGH 60/100 | Consider small entry |
| 2 | ETH/USD | 1434.17 | 55.57 | +0.22% | 2.85x | 58895 | STRONG 83/100 | HIGH 55/100 | Watch |
| 3 | ICNT/USD ⭐ | 0.2799 | 50.84 | +0.58% | 2.23x | 5750 | STRONG 75/100 | VERY_HIGH 72/100 | Watch |
| 4 | AAVE/USD | 85.4 | 45.09 | +0.58% | 4.63x | 6060 | STRONG 78/100 | HIGH 55/100 | Watch |
| 5 | XMR/USD ⭐ | 299.72 | 44.29 | +0.11% | 1.16x | 13437 | MODERATE 57/100 | HIGH 62/100 | Watch |
| 6 | PUMP/USD | 0.002377 | 42.67 | +0.68% | 4.12x | 3963 | STRONG 71/100 | HIGH 61/100 | Watch |
| 7 | AERO/USD ⭐ | 0.3271 | 38.79 | +0.12% | 3.76x | 2920 | STRONG 74/100 | HIGH 60/100 | Watch |

**Same-run overlap:** XPL/USD, XMR/USD, AERO/USD, ICNT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
