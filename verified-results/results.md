# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T07:37:33.611064+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49235647536
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8744e0e986fd0bfaeac7cd98ea0cd691419e98c1 (atomic ledger/results publication)
**Ledger generation:** 4083 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.0075 | 84.621 | 75.814 | +10.95% | +0.40% | 1.68x | 13.4 | 2026-12-14T07:37:25.308707+00:00 | Not calibrated | STRONG 82/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | SOL/USD | 57.9 | 71.854 | 59.865 | +0.82% | -0.21% | 2.30x | 1.7 | 2026-12-14T07:37:25.308707+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | CRO/USD | 0.03532 | 65.912 | 70.072 | +7.13% | +0.94% | 0.11x | 14.2 | 2026-12-14T07:37:25.308707+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | ETH/USD | 1484.93 | 59.014 | 62.187 | +1.07% | -0.09% | 0.73x | 0.7 | 2026-12-14T07:37:25.308707+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | MORPHO/USD | 1.357 | 57.802 | 51.262 | +3.54% | +0.50% | 1.41x | 8.8 | 2026-12-14T07:37:25.308707+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 6 | HBAR/USD | 0.04803 | 56.452 | 42.698 | +1.74% | -0.25% | 2.83x | 4.2 | 2026-12-14T07:37:25.308707+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 7 | XDG/USD | 0.048024 | 53.343 | 39.052 | +0.33% | -0.14% | 3.85x | 0.3 | 2026-12-14T07:37:25.308707+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.514 | 53.321 | 55.416 | +0.32% | +0.03% | 0.78x | 3.6 | 2026-12-14T07:37:25.308707+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ALGO/USD | 0.09512 | 52.937 | 53.806 | +2.33% | -0.38% | 1.10x | 6.3 | 2026-12-14T07:37:25.308707+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 10 | NIGHT/USD | 0.03825 | 50.867 | 42.969 | +0.55% | -0.13% | 1.86x | 2.6 | 2026-12-14T07:37:25.308707+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.631e-06 | 50.800 | 36.624 | +0.33% | -0.17% | 3.41x | 5.5 | 2026-12-14T07:37:25.308707+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 12 | LINK/USD | 7.3035 | 49.584 | 45.529 | +1.33% | -0.25% | 1.53x | 3.9 | 2026-12-14T07:37:25.308707+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 75.814 | 0.0075 | +0.40% | 1.68x |
| 2 | CRO/USD | 70.072 | 0.03532 | +0.94% | 0.11x |
| 3 | ETH/USD | 62.187 | 1484.93 | -0.09% | 0.73x |
| 4 | SOL/USD | 59.865 | 57.9 | -0.21% | 2.30x |
| 5 | NEAR/USD | 55.416 | 2.514 | +0.03% | 0.78x |
| 6 | ALGO/USD | 53.806 | 0.09512 | -0.38% | 1.10x |
| 7 | MORPHO/USD | 51.262 | 1.357 | +0.50% | 1.41x |
| 8 | LINK/USD | 45.529 | 7.3035 | -0.25% | 1.53x |
| 9 | NIGHT/USD | 42.969 | 0.03825 | -0.13% | 1.86x |
| 10 | HBAR/USD | 42.698 | 0.04803 | -0.25% | 2.83x |
| 11 | XDG/USD | 39.052 | 0.048024 | -0.14% | 3.85x |
| 12 | PEPE/USD | 36.624 | 3.631e-06 | -0.17% | 3.41x |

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

- Persisted scans: 4083; predictions: 39194; observations: 2470322.
- Matured sampled outcomes across 1/6/24/48h: 116124; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49235647536 · **Generation:** 4083 · **Legacy run:** 49235647536
**Main quote time:** 2026-12-14T07:37:33.611064+00:00 · **Legacy report time:** 2026-12-14T07:38:14.986997+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.0075 | 84.62 | +0.40% | 1.68x | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 2 | SOL/USD | 57.9 | 71.85 | -0.21% | 2.30x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | CRO/USD | 0.03532 | 65.91 | +0.94% | 0.11x | MODERATE 58/100 | VERY_HIGH 81/100 | Watch |
| 4 | ETH/USD | 1484.93 | 59.01 | -0.09% | 0.73x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 5 | MORPHO/USD ⭐ | 1.357 | 57.80 | +0.50% | 1.41x | STRONG 84/100 | HIGH 67/100 | Watch |
| 6 | HBAR/USD | 0.04803 | 56.45 | -0.25% | 2.83x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 7 | XDG/USD | 0.048024 | 53.34 | -0.14% | 3.85x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 8 | NEAR/USD | 2.514 | 53.32 | +0.03% | 0.78x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 9 | ALGO/USD | 0.09512 | 52.94 | -0.38% | 1.10x | WEAK 36/100 | HIGH 68/100 | Watch |
| 10 | NIGHT/USD | 0.03825 | 50.87 | -0.13% | 1.86x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 11 | PEPE/USD | 3.631e-06 | 50.80 | -0.17% | 3.41x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 12 | LINK/USD | 7.3035 | 49.58 | -0.25% | 1.53x | MODERATE 45/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00747 | 78.40 | +0.40% | 1.68x | 4017 | STRONG 89/100 | HIGH 61/100 | Consider small entry |
| 2 | MORPHO/USD ⭐ | 1.357 | 60.23 | +0.50% | 1.41x | 1689 | STRONG 80/100 | VERY_HIGH 73/100 | Watch |
| 3 | XPL/USD | 0.02699 | 59.35 | +0.37% | 1.59x | 4680 | STRONG 75/100 | HIGH 60/100 | Watch |

**Same-run overlap:** MON/USD, MORPHO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
