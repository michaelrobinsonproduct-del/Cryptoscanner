# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T01:25:25.508002+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48689191875
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a32877d3207db696e9cd379ddf73208fc646c241 (atomic ledger/results publication)
**Ledger generation:** 3741 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 595; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TEL/USD | 0.001535 | 113.314 | 79.695 | +7.04% | +3.79% | 2.47x | 6.5 | 2026-12-11T01:25:17.372424+00:00 | Not calibrated | STRONG 100/100 | HIGH 65/100 | Consider small entry | WATCH |
| 2 | SUI/USD | 0.5774 | 71.753 | 56.753 | +1.26% | +0.00% | 6.02x | 3.5 | 2026-12-11T01:25:17.372424+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ZEC/USD | 752.35 | 68.416 | 56.923 | +0.61% | +0.00% | 2.15x | 4.7 | 2026-12-11T01:25:17.372424+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.09791 | 63.342 | 59.680 | +1.40% | +0.16% | 1.28x | 10.2 | 2026-12-11T01:25:17.372424+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XRP/USD | 0.78286 | 57.662 | 56.968 | +0.33% | -0.17% | 1.15x | 0.6 | 2026-12-11T01:25:17.372424+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 6 | ETH/USD | 1458.13 | 57.225 | 58.923 | +0.68% | -0.19% | 0.93x | 1.7 | 2026-12-11T01:25:17.372424+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | SOL/USD | 58.41 | 56.401 | 59.701 | +0.79% | -0.34% | 0.84x | 1.7 | 2026-12-11T01:25:17.372424+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | LTC/USD | 36.37 | 55.770 | 58.858 | +0.94% | +0.19% | 0.59x | 5.5 | 2026-12-11T01:25:17.372424+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XLM/USD | 0.117852 | 54.496 | 50.831 | +0.48% | -0.22% | 1.48x | 4.1 | 2026-12-11T01:25:17.372424+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XBT/USD | 47198.2 | 54.450 | 59.786 | +0.69% | -0.21% | 0.57x | 0.0 | 2026-12-11T01:25:17.372424+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | NEAR/USD | 2.6414 | 52.969 | 58.635 | +0.87% | -0.20% | 0.54x | 4.9 | 2026-12-11T01:25:17.372424+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | STRK/USD | 0.04363 | 51.368 | 52.256 | +3.54% | -0.30% | 1.06x | 27.6 | 2026-12-11T01:25:17.372424+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TEL/USD | 79.695 | 0.001535 | +3.79% | 2.47x |
| 2 | XBT/USD | 59.786 | 47198.2 | -0.21% | 0.57x |
| 3 | SOL/USD | 59.701 | 58.41 | -0.34% | 0.84x |
| 4 | ALGO/USD | 59.680 | 0.09791 | +0.16% | 1.28x |
| 5 | ETH/USD | 58.923 | 1458.13 | -0.19% | 0.93x |
| 6 | LTC/USD | 58.858 | 36.37 | +0.19% | 0.59x |
| 7 | NEAR/USD | 58.635 | 2.6414 | -0.20% | 0.54x |
| 8 | XRP/USD | 56.968 | 0.78286 | -0.17% | 1.15x |
| 9 | ZEC/USD | 56.923 | 752.35 | +0.00% | 2.15x |
| 10 | SUI/USD | 56.753 | 0.5774 | +0.00% | 6.02x |
| 11 | STRK/USD | 52.256 | 0.04363 | -0.30% | 1.06x |
| 12 | XLM/USD | 50.831 | 0.117852 | -0.22% | 1.48x |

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

- Persisted scans: 3741; predictions: 35154; observations: 2265006.
- Matured sampled outcomes across 1/6/24/48h: 99998; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 656 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48689191875 · **Generation:** 3741 · **Legacy run:** 48689191875
**Main quote time:** 2026-12-11T01:25:25.508002+00:00 · **Legacy report time:** 2026-12-11T01:25:59.278796+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TEL/USD ⭐ | 0.001535 | 113.31 | +3.79% | 2.47x | STRONG 100/100 | HIGH 65/100 | Consider small entry |
| 2 | SUI/USD | 0.5774 | 71.75 | +0.00% | 6.02x | STRONG 81/100 | HIGH 55/100 | Watch |
| 3 | ZEC/USD | 752.35 | 68.42 | +0.00% | 2.15x | STRONG 79/100 | HIGH 55/100 | Watch |
| 4 | ALGO/USD ⭐ | 0.09791 | 63.34 | +0.16% | 1.28x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 5 | XRP/USD | 0.78286 | 57.66 | -0.17% | 1.15x | WEAK 39/100 | HIGH 68/100 | Watch |
| 6 | ETH/USD | 1458.13 | 57.23 | -0.19% | 0.93x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 7 | SOL/USD | 58.41 | 56.40 | -0.34% | 0.84x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 8 | LTC/USD | 36.37 | 55.77 | +0.19% | 0.59x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 9 | XLM/USD | 0.117852 | 54.50 | -0.22% | 1.48x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 10 | XBT/USD | 47198.2 | 54.45 | -0.21% | 0.57x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | NEAR/USD | 2.6414 | 52.97 | -0.20% | 0.54x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | STRK/USD | 0.04363 | 51.37 | -0.30% | 1.06x | WEAK 26/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TEL/USD ⭐ | 0.001525 | 88.62 | +3.79% | 2.47x | 12949 | STRONG 99/100 | VERY_HIGH 77/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.09815 | 58.39 | +0.16% | 1.28x | 13741 | MODERATE 59/100 | HIGH 61/100 | Watch |
| 3 | APE/USD | 0.052 | 50.77 | +0.70% | 1.21x | 6673 | MODERATE 55/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** TEL/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
