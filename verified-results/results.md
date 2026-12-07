# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T17:34:51.347189+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47879395964
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** f20373f69e86f54a7af5deac25acfda8f1196faf (atomic ledger/results publication)
**Ledger generation:** 3418 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 618; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 600; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.78426 | 80.537 | 68.259 | +1.96% | -0.54% | 3.12x | 0.9 | 2026-12-07T17:34:43.962044+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XPL/USD | 0.02568 | 79.647 | 74.200 | +9.65% | -1.91% | 7.33x | 11.7 | 2026-12-07T17:34:43.962044+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | TRX/USD | 0.265327 | 72.180 | 57.838 | +0.57% | -0.13% | 9.30x | 2.4 | 2026-12-07T17:34:43.962044+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XMR/USD | 310.52 | 67.651 | 78.372 | +4.12% | -0.51% | 0.18x | 10.9 | 2026-12-07T17:34:43.962044+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 5 | BCH/USD | 184.24 | 67.394 | 53.449 | +2.13% | -0.21% | 6.06x | 6.0 | 2026-12-07T17:34:43.962044+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.6e-06 | 67.249 | 71.518 | +2.59% | -0.41% | 0.78x | 2.8 | 2026-12-07T17:34:43.962044+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.4733 | 64.774 | 71.092 | +6.07% | +0.58% | 0.08x | 10.9 | 2026-12-07T17:34:43.962044+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 8 | XBT/USD | 47215 | 64.541 | 66.317 | +1.79% | -0.49% | 1.07x | 2.4 | 2026-12-07T17:34:43.962044+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 9 | ETH/USD | 1451.01 | 64.410 | 64.903 | +1.42% | -0.52% | 1.21x | 0.1 | 2026-12-07T17:34:43.962044+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 10 | CT/USD | 0.1432 | 57.473 | 66.762 | +6.15% | -0.14% | 0.14x | 14.0 | 2026-12-07T17:34:43.962044+00:00 | Not calibrated | WEAK 29/100 | EXTREME 94/100 | Do nothing | WATCH |
| 11 | VVV/USD | 24.158 | 56.493 | 66.687 | +2.95% | -0.45% | 0.21x | 7.9 | 2026-12-07T17:34:43.962044+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XLM/USD | 0.1214 | 52.508 | 59.400 | +1.46% | +0.16% | 0.23x | 3.3 | 2026-12-07T17:34:43.962044+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 78.372 | 310.52 | -0.51% | 0.18x |
| 2 | XPL/USD | 74.200 | 0.02568 | -1.91% | 7.33x |
| 3 | PEPE/USD | 71.518 | 3.6e-06 | -0.41% | 0.78x |
| 4 | PEARL/USD | 71.092 | 1.4733 | +0.58% | 0.08x |
| 5 | XRP/USD | 68.259 | 0.78426 | -0.54% | 3.12x |
| 6 | CT/USD | 66.762 | 0.1432 | -0.14% | 0.14x |
| 7 | VVV/USD | 66.687 | 24.158 | -0.45% | 0.21x |
| 8 | XBT/USD | 66.317 | 47215 | -0.49% | 1.07x |
| 9 | ETH/USD | 64.903 | 1451.01 | -0.52% | 1.21x |
| 10 | XLM/USD | 59.400 | 0.1214 | +0.16% | 0.23x |
| 11 | TRX/USD | 57.838 | 0.265327 | -0.13% | 9.30x |
| 12 | BCH/USD | 53.449 | 184.24 | -0.21% | 6.06x |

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

- Persisted scans: 3418; predictions: 31940; observations: 2073048.
- Matured sampled outcomes across 1/6/24/48h: 91099; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 625 (sampled only; not a success-rate estimate).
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

**Writer:** 47879395964 · **Generation:** 3418 · **Legacy run:** 47879395964
**Main quote time:** 2026-12-07T17:34:51.347189+00:00 · **Legacy report time:** 2026-12-07T17:35:34.734734+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD | 0.78426 | 80.54 | -0.54% | 3.12x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | XPL/USD | 0.02568 | 79.65 | -1.91% | 7.33x | MODERATE 65/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | TRX/USD | 0.265327 | 72.18 | -0.13% | 9.30x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | XMR/USD | 310.52 | 67.65 | -0.51% | 0.18x | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing |
| 5 | BCH/USD | 184.24 | 67.39 | -0.21% | 6.06x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 6 | PEPE/USD | 3.6e-06 | 67.25 | -0.41% | 0.78x | WEAK 39/100 | HIGH 68/100 | Watch |
| 7 | PEARL/USD | 1.4733 | 64.77 | +0.58% | 0.08x | MODERATE 57/100 | VERY_HIGH 81/100 | Watch |
| 8 | XBT/USD | 47215 | 64.54 | -0.49% | 1.07x | WEAK 42/100 | HIGH 68/100 | Watch |
| 9 | ETH/USD | 1451.01 | 64.41 | -0.52% | 1.21x | WEAK 42/100 | HIGH 68/100 | Watch |
| 10 | CT/USD | 0.1432 | 57.47 | -0.14% | 0.14x | WEAK 29/100 | EXTREME 94/100 | Do nothing |
| 11 | VVV/USD | 24.158 | 56.49 | -0.45% | 0.21x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XLM/USD | 0.1214 | 52.51 | +0.16% | 0.23x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MORPHO/USD | 1.27587 | 74.18 | +1.08% | 2.27x | 3604 | STRONG 82/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
