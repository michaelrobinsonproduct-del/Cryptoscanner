# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T12:13:02.287823+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47816648656
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 44e55beb49d38d8fd93a6e3f26ef96470ec1bda6 (atomic ledger/results publication)
**Ledger generation:** 3386 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 315.32 | 102.496 | 87.480 | +5.73% | +0.00% | 5.94x | 15.3 | 2026-12-07T12:12:55.956380+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.65e-06 | 97.307 | 81.757 | +4.02% | +0.11% | 4.73x | 2.7 | 2026-12-07T12:12:55.956380+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ETH/USD | 1471.25 | 86.972 | 73.786 | +2.83% | -0.36% | 3.23x | 2.1 | 2026-12-07T12:12:55.956380+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XRP/USD | 0.79369 | 76.025 | 77.224 | +3.18% | -0.60% | 1.18x | 0.1 | 2026-12-07T12:12:55.956380+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 5 | TAO/USD | 155.6139 | 68.196 | 54.282 | +0.29% | -0.22% | 4.31x | 5.5 | 2026-12-07T12:12:55.956380+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SOL/USD | 61.75 | 67.543 | 61.059 | +0.98% | -0.79% | 2.04x | 1.6 | 2026-12-07T12:12:55.956380+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XBT/USD | 47271.5 | 67.176 | 66.779 | +1.91% | -0.38% | 1.23x | 3.2 | 2026-12-07T12:12:55.956380+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 8 | LTC/USD | 35.01 | 62.718 | 60.233 | +0.95% | -0.40% | 1.45x | 2.9 | 2026-12-07T12:12:55.956380+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 9 | VVV/USD | 24.007 | 58.796 | 61.480 | +2.31% | -0.27% | 0.87x | 7.1 | 2026-12-07T12:12:55.956380+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | XDG/USD | 0.0496127 | 58.054 | 63.606 | +1.26% | -0.51% | 0.70x | 0.4 | 2026-12-07T12:12:55.956380+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.265985 | 56.212 | 58.928 | +0.82% | +0.04% | 0.71x | 3.4 | 2026-12-07T12:12:55.956380+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | NIGHT/USD | 0.04625 | 54.978 | 54.948 | +1.92% | -0.15% | 1.08x | 4.3 | 2026-12-07T12:12:55.956380+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 87.480 | 315.32 | +0.00% | 5.94x |
| 2 | PEPE/USD | 81.757 | 3.65e-06 | +0.11% | 4.73x |
| 3 | XRP/USD | 77.224 | 0.79369 | -0.60% | 1.18x |
| 4 | ETH/USD | 73.786 | 1471.25 | -0.36% | 3.23x |
| 5 | XBT/USD | 66.779 | 47271.5 | -0.38% | 1.23x |
| 6 | XDG/USD | 63.606 | 0.0496127 | -0.51% | 0.70x |
| 7 | VVV/USD | 61.480 | 24.007 | -0.27% | 0.87x |
| 8 | SOL/USD | 61.059 | 61.75 | -0.79% | 2.04x |
| 9 | LTC/USD | 60.233 | 35.01 | -0.40% | 1.45x |
| 10 | TRX/USD | 58.928 | 0.265985 | +0.04% | 0.71x |
| 11 | NIGHT/USD | 54.948 | 0.04625 | -0.15% | 1.08x |
| 12 | TAO/USD | 54.282 | 155.6139 | -0.22% | 4.31x |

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

- Persisted scans: 3386; predictions: 31556; observations: 2053752.
- Matured sampled outcomes across 1/6/24/48h: 89669; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 613 (sampled only; not a success-rate estimate).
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

**Writer:** 47816648656 · **Generation:** 3386 · **Legacy run:** 47816648656
**Main quote time:** 2026-12-07T12:13:02.287823+00:00 · **Legacy report time:** 2026-12-07T12:13:40.875736+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 315.32 | 102.50 | +0.00% | 5.94x | STRONG 90/100 | HIGH 61/100 | Watch |
| 2 | PEPE/USD ⭐ | 3.65e-06 | 97.31 | +0.11% | 4.73x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | ETH/USD | 1471.25 | 86.97 | -0.36% | 3.23x | STRONG 73/100 | HIGH 61/100 | Watch |
| 4 | XRP/USD | 0.79369 | 76.02 | -0.60% | 1.18x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 5 | TAO/USD | 155.6139 | 68.20 | -0.22% | 4.31x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 6 | SOL/USD | 61.75 | 67.54 | -0.79% | 2.04x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 7 | XBT/USD | 47271.5 | 67.18 | -0.38% | 1.23x | WEAK 44/100 | HIGH 68/100 | Watch |
| 8 | LTC/USD | 35.01 | 62.72 | -0.40% | 1.45x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 9 | VVV/USD | 24.007 | 58.80 | -0.27% | 0.87x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 10 | XDG/USD | 0.0496127 | 58.05 | -0.51% | 0.70x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | TRX/USD | 0.265985 | 56.21 | +0.04% | 0.71x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 12 | NIGHT/USD | 0.04625 | 54.98 | -0.15% | 1.08x | WEAK 37/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.65e-06 | 97.37 | +0.11% | 4.73x | 11482 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | KAS/USD | 0.02712 | 90.06 | +2.10% | 8.53x | 7514 | STRONG 95/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
