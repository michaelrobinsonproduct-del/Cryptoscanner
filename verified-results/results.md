# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T20:01:34.701106+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50532493467
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1b55198882487dfc55171e4069746b17969773e7 (atomic ledger/results publication)
**Ledger generation:** 4712 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 177.3447 | 98.371 | 97.975 | +7.99% | +0.14% | 0.97x | 4.1 | 2026-12-19T20:01:26.499578+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.0382 | 96.908 | 89.211 | +6.47% | -0.21% | 1.87x | 2.6 | 2026-12-19T20:01:26.499578+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PEPE/USD | 4.148e-06 | 82.496 | 84.799 | +4.77% | -0.12% | 0.83x | 7.2 | 2026-12-19T20:01:26.499578+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0497801 | 78.722 | 74.562 | +3.95% | +0.00% | 1.41x | 3.0 | 2026-12-19T20:01:26.499578+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XMR/USD | 371.81 | 78.522 | 77.622 | +3.87% | -0.46% | 1.32x | 8.9 | 2026-12-19T20:01:26.499578+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 6 | LTC/USD | 43.71 | 78.270 | 86.192 | +4.62% | +0.07% | 0.17x | 2.3 | 2026-12-19T20:01:26.499578+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SOL/USD | 59.81 | 72.366 | 79.050 | +3.67% | -0.05% | 0.36x | 3.3 | 2026-12-19T20:01:26.499578+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XRP/USD | 0.78946 | 70.637 | 72.581 | +2.52% | -0.21% | 0.91x | 0.1 | 2026-12-19T20:01:26.499578+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 9 | SUI/USD | 0.6019 | 70.466 | 67.562 | +1.91% | -0.12% | 1.35x | 1.7 | 2026-12-19T20:01:26.499578+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 10 | ENA/USD | 0.1271 | 68.867 | 81.115 | +5.65% | -1.24% | 0.40x | 15.7 | 2026-12-19T20:01:26.499578+00:00 | Not calibrated | WEAK 34/100 | EXTREME 86/100 | Do nothing | WATCH |
| 11 | XBT/USD | 46858.2 | 67.449 | 72.728 | +2.53% | -0.27% | 0.61x | 0.0 | 2026-12-19T20:01:26.499578+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | ETH/USD | 1542 | 65.258 | 67.631 | +1.81% | -0.35% | 0.94x | 0.1 | 2026-12-19T20:01:26.499578+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 97.975 | 177.3447 | +0.14% | 0.97x |
| 2 | NIGHT/USD | 89.211 | 0.0382 | -0.21% | 1.87x |
| 3 | LTC/USD | 86.192 | 43.71 | +0.07% | 0.17x |
| 4 | PEPE/USD | 84.799 | 4.148e-06 | -0.12% | 0.83x |
| 5 | ENA/USD | 81.115 | 0.1271 | -1.24% | 0.40x |
| 6 | SOL/USD | 79.050 | 59.81 | -0.05% | 0.36x |
| 7 | XMR/USD | 77.622 | 371.81 | -0.46% | 1.32x |
| 8 | XDG/USD | 74.562 | 0.0497801 | +0.00% | 1.41x |
| 9 | XBT/USD | 72.728 | 46858.2 | -0.27% | 0.61x |
| 10 | XRP/USD | 72.581 | 0.78946 | -0.21% | 0.91x |
| 11 | ETH/USD | 67.631 | 1542 | -0.35% | 0.94x |
| 12 | SUI/USD | 67.562 | 0.6019 | -0.12% | 1.35x |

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

- Persisted scans: 4712; predictions: 46408; observations: 2847335.
- Matured sampled outcomes across 1/6/24/48h: 136774; gap abstentions: 44882. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50532493467 · **Generation:** 4712 · **Legacy run:** 50532493467
**Main quote time:** 2026-12-19T20:01:34.701106+00:00 · **Legacy report time:** 2026-12-19T20:02:01.469152+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 177.3447 | 98.37 | +0.14% | 0.97x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 2 | NIGHT/USD | 0.0382 | 96.91 | -0.21% | 1.87x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 3 | PEPE/USD | 4.148e-06 | 82.50 | -0.12% | 0.83x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 4 | XDG/USD | 0.0497801 | 78.72 | +0.00% | 1.41x | STRONG 74/100 | HIGH 55/100 | Watch |
| 5 | XMR/USD | 371.81 | 78.52 | -0.46% | 1.32x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 6 | LTC/USD | 43.71 | 78.27 | +0.07% | 0.17x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 7 | SOL/USD | 59.81 | 72.37 | -0.05% | 0.36x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 8 | XRP/USD | 0.78946 | 70.64 | -0.21% | 0.91x | WEAK 40/100 | HIGH 68/100 | Watch |
| 9 | SUI/USD | 0.6019 | 70.47 | -0.12% | 1.35x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 10 | ENA/USD | 0.1271 | 68.87 | -1.24% | 0.40x | WEAK 34/100 | EXTREME 86/100 | Do nothing |
| 11 | XBT/USD | 46858.2 | 67.45 | -0.27% | 0.61x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 12 | ETH/USD | 1542 | 65.26 | -0.35% | 0.94x | WEAK 38/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ICP/USD | 1.544 | 76.55 | +0.32% | 1.84x | 2538 | STRONG 78/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
