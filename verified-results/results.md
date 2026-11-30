# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T00:59:18.236477+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46331679212
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 8c68066d59552543cf0b15696de45990aeee370a (atomic ledger/results publication)
**Ledger generation:** 2376 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 766.46 | 85.008 | 64.802 | +2.14% | +1.04% | 3.56x | 10.3 | 2026-11-30T00:59:11.493467+00:00 | Not calibrated | STRONG 93/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.9776 | 76.351 | 58.381 | +0.80% | +0.59% | 5.68x | 4.4 | 2026-11-30T00:59:11.493467+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1659.68 | 63.161 | 56.572 | +0.31% | -0.05% | 1.69x | 1.2 | 2026-11-30T00:59:11.493467+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 4 | FUN/USD | 0.01151 | 55.124 | 37.515 | +1.95% | +0.52% | 2.83x | 17.3 | 2026-11-30T00:59:11.493467+00:00 | Not calibrated | STRONG 78/100 | HIGH 66/100 | Watch | WATCH |
| 5 | WLD/USD | 0.2425 | 52.177 | 34.696 | +0.50% | +0.50% | 6.91x | 4.1 | 2026-11-30T00:59:11.493467+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 6 | XMR/USD | 411.53 | 52.037 | 57.616 | +0.93% | -0.03% | 0.46x | 7.8 | 2026-11-30T00:59:11.493467+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | XBT/USD | 60114.6 | 48.611 | 56.867 | +0.27% | +0.02% | 0.16x | 0.0 | 2026-11-30T00:59:11.493467+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.499e-06 | 43.352 | 50.120 | +0.81% | +0.46% | 0.09x | 5.7 | 2026-11-30T00:59:11.493467+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | QNT/USD | 136.79 | 39.228 | 40.217 | +0.55% | +0.07% | 0.87x | 2.2 | 2026-11-30T00:59:11.493467+00:00 | Not calibrated | WEAK 40/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SENT/USD | 0.024291 | 30.809 | 39.846 | +1.82% | -1.54% | 0.87x | 8.2 | 2026-11-30T00:59:11.493467+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 11 | ENA/USD | 0.0998 | 29.526 | 36.100 | +0.50% | +0.20% | 0.24x | 10.0 | 2026-11-30T00:59:11.493467+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | KAS/USD | 0.02599 | 29.182 | 27.135 | +0.27% | +0.35% | 1.03x | 15.4 | 2026-11-30T00:59:11.493467+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 64.802 | 766.46 | +1.04% | 3.56x |
| 2 | NEAR/USD | 58.381 | 2.9776 | +0.59% | 5.68x |
| 3 | XMR/USD | 57.616 | 411.53 | -0.03% | 0.46x |
| 4 | XBT/USD | 56.867 | 60114.6 | +0.02% | 0.16x |
| 5 | ETH/USD | 56.572 | 1659.68 | -0.05% | 1.69x |
| 6 | PEPE/USD | 50.120 | 3.499e-06 | +0.46% | 0.09x |
| 7 | QNT/USD | 40.217 | 136.79 | +0.07% | 0.87x |
| 8 | SENT/USD | 39.846 | 0.024291 | -1.54% | 0.87x |
| 9 | FUN/USD | 37.515 | 0.01151 | +0.52% | 2.83x |
| 10 | ENA/USD | 36.100 | 0.0998 | +0.20% | 0.24x |
| 11 | WLD/USD | 34.696 | 0.2425 | +0.50% | 6.91x |
| 12 | KAS/USD | 27.135 | 0.02599 | +0.35% | 1.03x |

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

- Persisted scans: 2376; predictions: 20873; observations: 1439398.
- Matured sampled outcomes across 1/6/24/48h: 53453; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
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

**Writer:** 46331679212 · **Generation:** 2376 · **Legacy run:** 46331679212
**Main quote time:** 2026-11-30T00:59:18.236477+00:00 · **Legacy report time:** 2026-11-30T01:00:19.975440+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 766.46 | 85.01 | +1.04% | 3.56x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.9776 | 76.35 | +0.59% | 5.68x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1659.68 | 63.16 | -0.05% | 1.69x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 4 | FUN/USD ⭐ | 0.01151 | 55.12 | +0.52% | 2.83x | STRONG 88/100 | HIGH 66/100 | Consider small entry |
| 5 | WLD/USD | 0.2425 | 52.18 | +0.50% | 6.91x | STRONG 81/100 | HIGH 60/100 | Watch |
| 6 | XMR/USD | 411.53 | 52.04 | -0.03% | 0.46x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | XBT/USD | 60114.6 | 48.61 | +0.02% | 0.16x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 8 | PEPE/USD | 3.499e-06 | 43.35 | +0.46% | 0.09x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 9 | QNT/USD | 136.79 | 39.23 | +0.07% | 0.87x | WEAK 40/100 | HIGH 62/100 | Watch |
| 10 | SENT/USD | 0.024291 | 30.81 | -1.54% | 0.87x | WEAK 20/100 | VERY_HIGH 84/100 | Do nothing |
| 11 | ENA/USD | 0.0998 | 29.53 | +0.20% | 0.24x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 12 | KAS/USD | 0.02599 | 29.18 | +0.35% | 1.03x | MODERATE 45/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 764.72 | 72.75 | +0.90% | 3.16x | 24198 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.9685 | 58.87 | +0.38% | 2.83x | 12544 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1659.06 | 56.14 | +0.15% | 1.13x | 39816 | MODERATE 63/100 | HIGH 62/100 | Watch |
| 4 | FUN/USD ⭐ | 0.01147 | 49.69 | +0.17% | 2.63x | 5026 | STRONG 75/100 | HIGH 66/100 | Watch |

**Same-run overlap:** ZEC/USD, NEAR/USD, ETH/USD, FUN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
