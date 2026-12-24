# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T17:20:19.369983+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51632334752
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6821dadbca46429cd78791133cb6e62ad8eec546 (atomic ledger/results publication)
**Ledger generation:** 5294 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 49819.4 | 106.190 | 96.908 | +5.99% | +0.50% | 1.68x | 0.0 | 2026-12-24T17:20:11.015392+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 775.69 | 99.966 | 97.294 | +8.99% | +0.84% | 0.85x | 5.4 | 2026-12-24T17:20:11.015392+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1319 | 99.010 | 80.191 | +4.68% | +0.76% | 2.62x | 15.2 | 2026-12-24T17:20:11.015392+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | XRP/USD | 0.81404 | 97.506 | 90.894 | +5.14% | -0.56% | 1.94x | 0.1 | 2026-12-24T17:20:11.015392+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 5 | LINK/USD | 8.01232 | 93.544 | 77.105 | +3.91% | +0.29% | 4.28x | 0.4 | 2026-12-24T17:20:11.015392+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | PUMP/USD | 0.003082 | 87.970 | 87.882 | +10.39% | +1.15% | 0.43x | 9.8 | 2026-12-24T17:20:11.015392+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5882 | 85.612 | 72.593 | +2.63% | +0.26% | 2.17x | 1.7 | 2026-12-24T17:20:11.015392+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | SOL/USD | 61.4 | 84.964 | 80.690 | +3.79% | +0.08% | 1.39x | 1.6 | 2026-12-24T17:20:11.015392+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ETH/USD | 1582.44 | 82.716 | 81.549 | +3.80% | +0.31% | 0.96x | 0.1 | 2026-12-24T17:20:11.015392+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 10 | HBAR/USD | 0.04818 | 81.460 | 73.634 | +5.66% | +0.19% | 1.69x | 4.2 | 2026-12-24T17:20:11.015392+00:00 | Not calibrated | STRONG 76/100 | HIGH 60/100 | Watch | WATCH |
| 11 | VVV/USD | 33.673 | 74.100 | 78.197 | +3.93% | -0.30% | 0.74x | 8.6 | 2026-12-24T17:20:11.015392+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | LIGHTER/USD | 2.459 | 72.913 | 76.278 | +6.59% | +0.33% | 0.50x | 8.1 | 2026-12-24T17:20:11.015392+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.294 | 775.69 | +0.84% | 0.85x |
| 2 | XBT/USD | 96.908 | 49819.4 | +0.50% | 1.68x |
| 3 | XRP/USD | 90.894 | 0.81404 | -0.56% | 1.94x |
| 4 | PUMP/USD | 87.882 | 0.003082 | +1.15% | 0.43x |
| 5 | ETH/USD | 81.549 | 1582.44 | +0.31% | 0.96x |
| 6 | SOL/USD | 80.690 | 61.4 | +0.08% | 1.39x |
| 7 | ENA/USD | 80.191 | 0.1319 | +0.76% | 2.62x |
| 8 | VVV/USD | 78.197 | 33.673 | -0.30% | 0.74x |
| 9 | LINK/USD | 77.105 | 8.01232 | +0.29% | 4.28x |
| 10 | LIGHTER/USD | 76.278 | 2.459 | +0.33% | 0.50x |
| 11 | HBAR/USD | 73.634 | 0.04818 | +0.19% | 1.69x |
| 12 | SUI/USD | 72.593 | 0.5882 | +0.26% | 2.17x |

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

- Persisted scans: 5294; predictions: 51270; observations: 3197094.
- Matured sampled outcomes across 1/6/24/48h: 151791; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1118 (sampled only; not a success-rate estimate).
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

**Writer:** 51632334752 · **Generation:** 5294 · **Legacy run:** 51632334752
**Main quote time:** 2026-12-24T17:20:19.369983+00:00 · **Legacy report time:** 2026-12-24T17:20:44.647074+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 49819.4 | 106.19 | +0.50% | 1.68x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD | 775.69 | 99.97 | +0.84% | 0.85x | STRONG 80/100 | HIGH 62/100 | Watch |
| 3 | ENA/USD ⭐ | 0.1319 | 99.01 | +0.76% | 2.62x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | XRP/USD | 0.81404 | 97.51 | -0.56% | 1.94x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 5 | LINK/USD ⭐ | 8.01232 | 93.54 | +0.29% | 4.28x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | PUMP/USD | 0.003082 | 87.97 | +1.15% | 0.43x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 7 | SUI/USD ⭐ | 0.5882 | 85.61 | +0.26% | 2.17x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | SOL/USD ⭐ | 61.4 | 84.96 | +0.08% | 1.39x | STRONG 87/100 | HIGH 55/100 | Watch |
| 9 | ETH/USD | 1582.44 | 82.72 | +0.31% | 0.96x | STRONG 71/100 | HIGH 62/100 | Watch |
| 10 | HBAR/USD ⭐ | 0.04818 | 81.46 | +0.19% | 1.69x | STRONG 86/100 | HIGH 60/100 | Watch |
| 11 | VVV/USD | 33.673 | 74.10 | -0.30% | 0.74x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 12 | LIGHTER/USD | 2.459 | 72.91 | +0.33% | 0.50x | MODERATE 66/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 49823.5 | 100.00 | +0.50% | 1.68x | 154185 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LINK/USD ⭐ | 8.01054 | 96.51 | +0.29% | 4.28x | 5767 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 61.38 | 95.56 | +0.08% | 1.39x | 32850 | STRONG 93/100 | HIGH 55/100 | Watch |
| 4 | ENA/USD ⭐ | 0.1319 | 93.76 | +0.76% | 2.62x | 7509 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 5 | SUI/USD ⭐ | 0.5882 | 85.68 | +0.26% | 2.17x | 6931 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | HBAR/USD ⭐ | 0.04817 | 83.68 | +0.19% | 1.69x | 4175 | STRONG 87/100 | HIGH 60/100 | Watch |

**Same-run overlap:** XBT/USD, ENA/USD, LINK/USD, SUI/USD, SOL/USD, HBAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
