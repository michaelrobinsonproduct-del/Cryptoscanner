# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T03:32:40.742324+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52441344042
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 41e7c216480abdf1b6dbeec83dc0ba7f5b0c207a (atomic ledger/results publication)
**Ledger generation:** 5748 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUST/USD | 0.10351 | 101.167 | 61.167 | +9.33% | +8.27% | 2.87x | 36.7 | 2026-12-29T03:32:32.893497+00:00 | Not calibrated | STRONG 90/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.11157 | 78.912 | 72.383 | +4.65% | +1.01% | 1.15x | 8.1 | 2026-12-29T03:32:32.893497+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ZEC/USD | 825.17 | 75.965 | 59.912 | +1.00% | +0.21% | 6.12x | 4.1 | 2026-12-29T03:32:32.893497+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | KMNO/USD | 0.01936 | 71.902 | 73.108 | +10.19% | +0.63% | 0.57x | 5.2 | 2026-12-29T03:32:32.893497+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.04175 | 67.874 | 58.302 | +2.23% | -1.07% | 2.49x | 4.8 | 2026-12-29T03:32:32.893497+00:00 | Not calibrated | MODERATE 64/100 | HIGH 65/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.2315 | 62.362 | 60.348 | +1.15% | +0.32% | 1.04x | 3.6 | 2026-12-29T03:32:32.893497+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 7 | TAO/USD | 178.2404 | 62.086 | 58.764 | +0.58% | +0.28% | 1.19x | 0.6 | 2026-12-29T03:32:32.893497+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 8 | AKE/USD | 0.00040263 | 58.992 | 66.646 | +8.29% | -3.39% | 1.93x | 19.7 | 2026-12-29T03:32:32.893497+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 9 | ADA/USD | 0.124864 | 54.559 | 47.395 | +1.12% | +0.00% | 1.72x | 2.8 | 2026-12-29T03:32:32.893497+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |
| 10 | TRAC/USD | 0.2318 | 53.169 | 61.635 | +5.65% | +0.17% | 0.07x | 17.2 | 2026-12-29T03:32:32.893497+00:00 | Not calibrated | WEAK 42/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | ETH/USD | 1580.16 | 52.984 | 58.114 | +0.45% | +0.07% | 0.45x | 0.1 | 2026-12-29T03:32:32.893497+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | HYPE/USD | 69.09 | 52.768 | 56.105 | +0.26% | +0.14% | 0.59x | 1.4 | 2026-12-29T03:32:32.893497+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | KMNO/USD | 73.108 | 0.01936 | +0.63% | 0.57x |
| 2 | ALGO/USD | 72.383 | 0.11157 | +1.01% | 1.15x |
| 3 | AKE/USD | 66.646 | 0.00040263 | -3.39% | 1.93x |
| 4 | TRAC/USD | 61.635 | 0.2318 | +0.17% | 0.07x |
| 5 | TRUST/USD | 61.167 | 0.10351 | +8.27% | 2.87x |
| 6 | NEAR/USD | 60.348 | 2.2315 | +0.32% | 1.04x |
| 7 | ZEC/USD | 59.912 | 825.17 | +0.21% | 6.12x |
| 8 | TAO/USD | 58.764 | 178.2404 | +0.28% | 1.19x |
| 9 | NIGHT/USD | 58.302 | 0.04175 | -1.07% | 2.49x |
| 10 | ETH/USD | 58.114 | 1580.16 | +0.07% | 0.45x |
| 11 | HYPE/USD | 56.105 | 69.09 | +0.14% | 0.59x |
| 12 | ADA/USD | 47.395 | 0.124864 | +0.00% | 1.72x |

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

- Persisted scans: 5748; predictions: 55085; observations: 3471160.
- Matured sampled outcomes across 1/6/24/48h: 167940; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1137 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52441344042 · **Generation:** 5748 · **Legacy run:** 52441344042
**Main quote time:** 2026-12-29T03:32:40.742324+00:00 · **Legacy report time:** 2026-12-29T03:33:16.791429+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.10351 | 101.17 | +8.27% | 2.87x | STRONG 100/100 | VERY_HIGH 82/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.11157 | 78.91 | +1.01% | 1.15x | STRONG 84/100 | HIGH 62/100 | Watch |
| 3 | ZEC/USD ⭐ | 825.17 | 75.96 | +0.21% | 6.12x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | KMNO/USD | 0.01936 | 71.90 | +0.63% | 0.57x | MODERATE 66/100 | VERY_HIGH 82/100 | Watch |
| 5 | NIGHT/USD | 0.04175 | 67.87 | -1.07% | 2.49x | MODERATE 64/100 | HIGH 65/100 | Watch |
| 6 | NEAR/USD ⭐ | 2.2315 | 62.36 | +0.32% | 1.04x | STRONG 76/100 | HIGH 62/100 | Watch |
| 7 | TAO/USD | 178.2404 | 62.09 | +0.28% | 1.19x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 8 | AKE/USD | 0.00040263 | 58.99 | -3.39% | 1.93x | WEAK 44/100 | VERY_HIGH 83/100 | Do nothing |
| 9 | ADA/USD | 0.124864 | 54.56 | +0.00% | 1.72x | MODERATE 62/100 | HIGH 55/100 | Watch |
| 10 | TRAC/USD | 0.2318 | 53.17 | +0.17% | 0.07x | WEAK 42/100 | EXTREME 88/100 | Do nothing |
| 11 | ETH/USD | 1580.16 | 52.98 | +0.07% | 0.45x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 12 | HYPE/USD | 69.09 | 52.77 | +0.14% | 0.59x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.1039 | 88.22 | +8.27% | 2.87x | 5286 | STRONG 99/100 | VERY_HIGH 82/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.11176 | 81.95 | +1.01% | 1.15x | 6821 | STRONG 86/100 | HIGH 62/100 | Watch |
| 3 | CRV/USD | 0.13436 | 66.03 | +1.23% | 3.14x | 2956 | STRONG 88/100 | HIGH 60/100 | Watch |
| 4 | ZEC/USD ⭐ | 824.11 | 64.48 | +0.21% | 6.12x | 22462 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 5 | NEAR/USD ⭐ | 2.2314 | 57.46 | +0.32% | 1.04x | 12352 | STRONG 74/100 | HIGH 62/100 | Watch |

**Same-run overlap:** TRUST/USD, ALGO/USD, ZEC/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
