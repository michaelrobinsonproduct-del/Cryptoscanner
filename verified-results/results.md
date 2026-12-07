# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T11:09:16.571649+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47806407851
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** fa944b4866a93912dfe71d2aea8ed1c0ab29e027 (atomic ledger/results publication)
**Ledger generation:** 3380 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 315.81 | 84.149 | 89.760 | +5.89% | -0.22% | 0.55x | 13.0 | 2026-12-07T11:09:08.176520+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | XRP/USD | 0.79909 | 76.544 | 81.888 | +3.89% | -0.37% | 0.65x | 0.6 | 2026-12-07T11:09:08.176520+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | XLM/USD | 0.123596 | 75.200 | 75.724 | +3.29% | +0.50% | 0.70x | 3.2 | 2026-12-07T11:09:08.176520+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ETH/USD | 1480.9 | 74.985 | 78.852 | +3.51% | -0.13% | 0.68x | 1.4 | 2026-12-07T11:09:08.176520+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.653e-06 | 74.334 | 80.992 | +4.10% | -0.62% | 0.65x | 5.5 | 2026-12-07T11:09:08.176520+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XBT/USD | 47600.9 | 73.669 | 72.244 | +2.62% | +0.02% | 1.13x | 2.2 | 2026-12-07T11:09:08.176520+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5946 | 67.194 | 62.861 | +1.36% | -0.12% | 1.49x | 3.4 | 2026-12-07T11:09:08.176520+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0501091 | 65.498 | 70.770 | +2.27% | -0.27% | 0.61x | 0.2 | 2026-12-07T11:09:08.176520+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | SPACE/USD | 0.005137 | 64.491 | 71.909 | +8.38% | +0.14% | 0.19x | 7.8 | 2026-12-07T11:09:08.176520+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | SOL/USD | 62.16 | 64.427 | 65.757 | +1.65% | +0.24% | 0.75x | 1.6 | 2026-12-07T11:09:08.176520+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | VVV/USD | 24.342 | 59.346 | 69.771 | +3.73% | -0.96% | 0.44x | 11.5 | 2026-12-07T11:09:08.176520+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 12 | ADA/USD | 0.130881 | 59.078 | 62.871 | +1.54% | -0.36% | 0.80x | 5.9 | 2026-12-07T11:09:08.176520+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 89.760 | 315.81 | -0.22% | 0.55x |
| 2 | XRP/USD | 81.888 | 0.79909 | -0.37% | 0.65x |
| 3 | PEPE/USD | 80.992 | 3.653e-06 | -0.62% | 0.65x |
| 4 | ETH/USD | 78.852 | 1480.9 | -0.13% | 0.68x |
| 5 | XLM/USD | 75.724 | 0.123596 | +0.50% | 0.70x |
| 6 | XBT/USD | 72.244 | 47600.9 | +0.02% | 1.13x |
| 7 | SPACE/USD | 71.909 | 0.005137 | +0.14% | 0.19x |
| 8 | XDG/USD | 70.770 | 0.0501091 | -0.27% | 0.61x |
| 9 | VVV/USD | 69.771 | 24.342 | -0.96% | 0.44x |
| 10 | SOL/USD | 65.757 | 62.16 | +0.24% | 0.75x |
| 11 | ADA/USD | 62.871 | 0.130881 | -0.36% | 0.80x |
| 12 | SUI/USD | 62.861 | 0.5946 | -0.12% | 1.49x |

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

- Persisted scans: 3380; predictions: 31484; observations: 2050104.
- Matured sampled outcomes across 1/6/24/48h: 89393; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47806407851 · **Generation:** 3380 · **Legacy run:** 47806407851
**Main quote time:** 2026-12-07T11:09:16.571649+00:00 · **Legacy report time:** 2026-12-07T11:09:48.678561+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 315.81 | 84.15 | -0.22% | 0.55x | WEAK 42/100 | VERY_HIGH 82/100 | Watch |
| 2 | XRP/USD | 0.79909 | 76.54 | -0.37% | 0.65x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 3 | XLM/USD | 0.123596 | 75.20 | +0.50% | 0.70x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 4 | ETH/USD | 1480.9 | 74.99 | -0.13% | 0.68x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 5 | PEPE/USD | 3.653e-06 | 74.33 | -0.62% | 0.65x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 6 | XBT/USD | 47600.9 | 73.67 | +0.02% | 1.13x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 7 | SUI/USD | 0.5946 | 67.19 | -0.12% | 1.49x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 8 | XDG/USD | 0.0501091 | 65.50 | -0.27% | 0.61x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 9 | SPACE/USD | 0.005137 | 64.49 | +0.14% | 0.19x | MODERATE 52/100 | VERY_HIGH 82/100 | Watch |
| 10 | SOL/USD | 62.16 | 64.43 | +0.24% | 0.75x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 11 | VVV/USD | 24.342 | 59.35 | -0.96% | 0.44x | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing |
| 12 | ADA/USD | 0.130881 | 59.08 | -0.36% | 0.80x | WEAK 35/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BCH/USD | 186.13 | 76.86 | +0.20% | 1.73x | 4284 | STRONG 83/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
