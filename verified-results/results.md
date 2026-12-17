# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T06:50:51.562198+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49994566906
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1373a28168860cff1b2cb73fbdef7b06659bb322 (atomic ledger/results publication)
**Ledger generation:** 4467 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | AAVE/USD | 92.15 | 100.661 | 88.467 | +6.78% | -0.56% | 3.43x | 6.5 | 2026-12-17T06:50:43.416687+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | LINK/USD | 7.36721 | 97.582 | 93.118 | +5.91% | +0.03% | 1.43x | 6.5 | 2026-12-17T06:50:43.416687+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1078 | 91.725 | 82.683 | +5.38% | -1.19% | 3.74x | 9.3 | 2026-12-17T06:50:43.416687+00:00 | Not calibrated | STRONG 76/100 | HIGH 65/100 | Watch | WATCH |
| 4 | HYPE/USD | 65.47 | 91.416 | 75.498 | +3.04% | +0.18% | 6.75x | 1.5 | 2026-12-17T06:50:43.416687+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SOL/USD | 55.84 | 90.665 | 75.951 | +3.12% | +0.14% | 2.40x | 1.8 | 2026-12-17T06:50:43.416687+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XLM/USD | 0.11696 | 90.568 | 76.115 | +3.12% | -0.11% | 7.36x | 1.5 | 2026-12-17T06:50:43.416687+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ETH/USD | 1406.36 | 88.854 | 79.460 | +3.50% | +0.24% | 1.82x | 0.1 | 2026-12-17T06:50:43.416687+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | XBT/USD | 45151.6 | 83.940 | 73.622 | +2.66% | +0.30% | 1.88x | 0.0 | 2026-12-17T06:50:43.416687+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | FARTCOIN/USD | 0.0683 | 78.316 | 77.235 | +8.67% | -0.07% | 1.14x | 17.6 | 2026-12-17T06:50:43.416687+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5456 | 75.467 | 78.927 | +3.55% | +0.29% | 0.51x | 1.8 | 2026-12-17T06:50:43.416687+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TAO/USD | 157.6248 | 73.052 | 81.172 | +4.24% | -0.39% | 0.38x | 6.1 | 2026-12-17T06:50:43.416687+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | PEPE/USD | 3.801e-06 | 72.570 | 81.851 | +4.62% | -0.31% | 0.23x | 7.9 | 2026-12-17T06:50:43.416687+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LINK/USD | 93.118 | 7.36721 | +0.03% | 1.43x |
| 2 | AAVE/USD | 88.467 | 92.15 | -0.56% | 3.43x |
| 3 | ENA/USD | 82.683 | 0.1078 | -1.19% | 3.74x |
| 4 | PEPE/USD | 81.851 | 3.801e-06 | -0.31% | 0.23x |
| 5 | TAO/USD | 81.172 | 157.6248 | -0.39% | 0.38x |
| 6 | ETH/USD | 79.460 | 1406.36 | +0.24% | 1.82x |
| 7 | SUI/USD | 78.927 | 0.5456 | +0.29% | 0.51x |
| 8 | FARTCOIN/USD | 77.235 | 0.0683 | -0.07% | 1.14x |
| 9 | XLM/USD | 76.115 | 0.11696 | -0.11% | 7.36x |
| 10 | SOL/USD | 75.951 | 55.84 | +0.14% | 2.40x |
| 11 | HYPE/USD | 75.498 | 65.47 | +0.18% | 6.75x |
| 12 | XBT/USD | 73.622 | 45151.6 | +0.30% | 1.88x |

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

- Persisted scans: 4467; predictions: 43476; observations: 2700320.
- Matured sampled outcomes across 1/6/24/48h: 128141; gap abstentions: 40858. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49994566906 · **Generation:** 4467 · **Legacy run:** 49994566906
**Main quote time:** 2026-12-17T06:50:51.562198+00:00 · **Legacy report time:** 2026-12-17T06:51:30.244201+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | AAVE/USD | 92.15 | 100.66 | -0.56% | 3.43x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | LINK/USD | 7.36721 | 97.58 | +0.03% | 1.43x | STRONG 84/100 | HIGH 55/100 | Watch |
| 3 | ENA/USD | 0.1078 | 91.73 | -1.19% | 3.74x | STRONG 76/100 | HIGH 65/100 | Watch |
| 4 | HYPE/USD ⭐ | 65.47 | 91.42 | +0.18% | 6.75x | STRONG 100/100 | HIGH 55/100 | Watch |
| 5 | SOL/USD ⭐ | 55.84 | 90.67 | +0.14% | 2.40x | STRONG 100/100 | HIGH 55/100 | Watch |
| 6 | XLM/USD | 0.11696 | 90.57 | -0.11% | 7.36x | STRONG 75/100 | HIGH 61/100 | Watch |
| 7 | ETH/USD ⭐ | 1406.36 | 88.85 | +0.24% | 1.82x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 8 | XBT/USD ⭐ | 45151.6 | 83.94 | +0.30% | 1.88x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 9 | FARTCOIN/USD | 0.0683 | 78.32 | -0.07% | 1.14x | WEAK 44/100 | VERY_HIGH 74/100 | Watch |
| 10 | SUI/USD | 0.5456 | 75.47 | +0.29% | 0.51x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 11 | TAO/USD | 157.6248 | 73.05 | -0.39% | 0.38x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 12 | PEPE/USD | 3.801e-06 | 72.57 | -0.31% | 0.23x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1406.8 | 96.11 | +0.24% | 1.82x | 53456 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 65.48 | 94.14 | +0.18% | 6.75x | 16698 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | SOL/USD ⭐ | 55.9 | 93.23 | +0.14% | 2.40x | 30420 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD ⭐ | 45191.3 | 89.41 | +0.30% | 1.88x | 207303 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** HYPE/USD, SOL/USD, ETH/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
