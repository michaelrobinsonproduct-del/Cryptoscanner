# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T12:55:01.542315+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50488518874
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 601ae5bed26c51bd78d0e38e23efbdacb7f25f5c (atomic ledger/results publication)
**Ledger generation:** 4682 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03922 | 112.701 | 93.068 | +9.31% | +0.93% | 4.23x | 2.5 | 2026-12-19T12:54:55.380150+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 180.6364 | 105.098 | 97.343 | +9.99% | +0.45% | 1.55x | 5.3 | 2026-12-19T12:54:55.380150+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SUI/USD | 0.6156 | 101.512 | 83.819 | +4.23% | +0.54% | 2.65x | 1.6 | 2026-12-19T12:54:55.380150+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | WLD/USD | 0.2579 | 88.831 | 83.934 | +9.93% | +1.10% | 0.94x | 3.9 | 2026-12-19T12:54:55.380150+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 5 | PEPE/USD | 4.181e-06 | 87.147 | 91.255 | +5.61% | +0.07% | 0.55x | 2.4 | 2026-12-19T12:54:55.380150+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0498617 | 86.337 | 77.380 | +4.12% | +0.24% | 1.78x | 0.2 | 2026-12-19T12:54:55.380150+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | XBT/USD | 47163.2 | 83.868 | 77.400 | +3.20% | +0.19% | 1.55x | 0.0 | 2026-12-19T12:54:55.380150+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.407 | 82.699 | 69.722 | +2.25% | +0.32% | 2.14x | 2.1 | 2026-12-19T12:54:55.380150+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | SOL/USD | 60.19 | 82.061 | 84.504 | +4.33% | +0.02% | 0.75x | 1.7 | 2026-12-19T12:54:55.380150+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | STRK/USD | 0.04751 | 79.774 | 76.162 | +7.37% | +1.52% | 0.60x | 18.9 | 2026-12-19T12:54:55.380150+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | SKY/USD | 0.04862 | 77.376 | 71.426 | +5.81% | +0.35% | 1.42x | 2.1 | 2026-12-19T12:54:55.380150+00:00 | Not calibrated | STRONG 84/100 | HIGH 60/100 | Watch | WATCH |
| 12 | ETH/USD | 1562.14 | 74.050 | 76.939 | +3.14% | +0.11% | 0.66x | 0.1 | 2026-12-19T12:54:55.380150+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 97.343 | 180.6364 | +0.45% | 1.55x |
| 2 | NIGHT/USD | 93.068 | 0.03922 | +0.93% | 4.23x |
| 3 | PEPE/USD | 91.255 | 4.181e-06 | +0.07% | 0.55x |
| 4 | SOL/USD | 84.504 | 60.19 | +0.02% | 0.75x |
| 5 | WLD/USD | 83.934 | 0.2579 | +1.10% | 0.94x |
| 6 | SUI/USD | 83.819 | 0.6156 | +0.54% | 2.65x |
| 7 | XBT/USD | 77.400 | 47163.2 | +0.19% | 1.55x |
| 8 | XDG/USD | 77.380 | 0.0498617 | +0.24% | 1.78x |
| 9 | ETH/USD | 76.939 | 1562.14 | +0.11% | 0.66x |
| 10 | STRK/USD | 76.162 | 0.04751 | +1.52% | 0.60x |
| 11 | SKY/USD | 71.426 | 0.04862 | +0.35% | 1.42x |
| 12 | NEAR/USD | 69.722 | 2.407 | +0.32% | 2.14x |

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

- Persisted scans: 4682; predictions: 46048; observations: 2829295.
- Matured sampled outcomes across 1/6/24/48h: 136054; gap abstentions: 44215. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50488518874 · **Generation:** 4682 · **Legacy run:** 50488518874
**Main quote time:** 2026-12-19T12:55:01.542315+00:00 · **Legacy report time:** 2026-12-19T12:55:30.212403+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03922 | 112.70 | +0.93% | 4.23x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD | 180.6364 | 105.10 | +0.45% | 1.55x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | SUI/USD ⭐ | 0.6156 | 101.51 | +0.54% | 2.65x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | WLD/USD ⭐ | 0.2579 | 88.83 | +1.10% | 0.94x | STRONG 84/100 | HIGH 62/100 | Watch |
| 5 | PEPE/USD | 4.181e-06 | 87.15 | +0.07% | 0.55x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 6 | XDG/USD | 0.0498617 | 86.34 | +0.24% | 1.78x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 7 | XBT/USD ⭐ | 47163.2 | 83.87 | +0.19% | 1.55x | STRONG 87/100 | HIGH 55/100 | Watch |
| 8 | NEAR/USD | 2.407 | 82.70 | +0.32% | 2.14x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 9 | SOL/USD | 60.19 | 82.06 | +0.02% | 0.75x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 10 | STRK/USD ⭐ | 0.04751 | 79.77 | +1.52% | 0.60x | STRONG 75/100 | VERY_HIGH 76/100 | Watch |
| 11 | SKY/USD ⭐ | 0.04862 | 77.38 | +0.35% | 1.42x | STRONG 94/100 | HIGH 60/100 | Watch |
| 12 | ETH/USD ⭐ | 1562.14 | 74.05 | +0.11% | 0.66x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03925 | 100.00 | +1.19% | 3.86x | 21823 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SUI/USD ⭐ | 0.6156 | 100.00 | +0.23% | 1.67x | 7464 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 47147.1 | 92.07 | +0.18% | 1.39x | 170367 | STRONG 91/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD ⭐ | 1561.98 | 90.78 | +0.15% | 1.23x | 57777 | STRONG 80/100 | HIGH 62/100 | Watch |
| 5 | SKY/USD ⭐ | 0.04862 | 84.68 | +0.35% | 1.42x | 3077 | STRONG 97/100 | HIGH 60/100 | Watch |
| 6 | STRK/USD ⭐ | 0.04751 | 79.21 | +0.85% | 1.07x | 5181 | STRONG 80/100 | HIGH 68/100 | Watch |
| 7 | WLD/USD ⭐ | 0.2579 | 79.17 | +0.62% | 1.19x | 10546 | STRONG 85/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NIGHT/USD, SUI/USD, WLD/USD, XBT/USD, STRK/USD, SKY/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
