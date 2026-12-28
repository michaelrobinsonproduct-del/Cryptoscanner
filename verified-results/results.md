# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T22:21:41.870539+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52397773625
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8d18df716c751fdc311a0b295219a83f399cd474 (atomic ledger/results publication)
**Ledger generation:** 5718 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 35.925 | 84.779 | 92.612 | +11.61% | -1.48% | 0.96x | 14.8 | 2026-12-28T22:21:37.333122+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 2 | MON/USD | 0.0092 | 73.975 | 67.173 | +4.78% | +0.22% | 1.57x | 10.9 | 2026-12-28T22:21:37.333122+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | NIGHT/USD | 0.03995 | 65.300 | 51.675 | +1.97% | -0.27% | 3.59x | 10.0 | 2026-12-28T22:21:37.333122+00:00 | Not calibrated | MODERATE 58/100 | HIGH 67/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.1053 | 62.160 | 60.743 | +3.02% | +0.31% | 0.98x | 3.8 | 2026-12-28T22:21:37.333122+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ZEC/USD | 801.25 | 50.892 | 58.248 | +0.78% | +0.02% | 0.25x | 4.4 | 2026-12-28T22:21:37.333122+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.00341 | 48.954 | 56.844 | +1.91% | -0.87% | 0.65x | 8.8 | 2026-12-28T22:21:37.333122+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | TRUMP/USD | 0.7547 | 46.501 | 51.288 | +3.12% | -0.01% | 0.53x | 6.6 | 2026-12-28T22:21:37.333122+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 8 | DGAI/USD | 0.71793 | 36.928 | 38.105 | +0.70% | -0.18% | 0.97x | 20.8 | 2026-12-28T22:21:37.333122+00:00 | Not calibrated | WEAK 13/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 9 | PEARL/USD | 1.3586 | 35.341 | 40.677 | +1.08% | -0.36% | 0.65x | 5.9 | 2026-12-28T22:21:37.333122+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | SKY/USD | 0.04449 | 32.909 | 36.938 | +1.00% | +0.11% | 0.54x | 6.7 | 2026-12-28T22:21:37.333122+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | FARTCOIN/USD | 0.06645 | 31.733 | 38.131 | +1.28% | +0.11% | 0.31x | 12.1 | 2026-12-28T22:21:37.333122+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | JTO/USD | 0.16497 | 31.057 | 40.289 | +1.99% | -0.48% | 0.32x | 9.1 | 2026-12-28T22:21:37.333122+00:00 | Not calibrated | WEAK 21/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 92.612 | 35.925 | -1.48% | 0.96x |
| 2 | MON/USD | 67.173 | 0.0092 | +0.22% | 1.57x |
| 3 | ALGO/USD | 60.743 | 0.1053 | +0.31% | 0.98x |
| 4 | ZEC/USD | 58.248 | 801.25 | +0.02% | 0.25x |
| 5 | PUMP/USD | 56.844 | 0.00341 | -0.87% | 0.65x |
| 6 | NIGHT/USD | 51.675 | 0.03995 | -0.27% | 3.59x |
| 7 | TRUMP/USD | 51.288 | 0.7547 | -0.01% | 0.53x |
| 8 | PEARL/USD | 40.677 | 1.3586 | -0.36% | 0.65x |
| 9 | JTO/USD | 40.289 | 0.16497 | -0.48% | 0.32x |
| 10 | FARTCOIN/USD | 38.131 | 0.06645 | +0.11% | 0.31x |
| 11 | DGAI/USD | 38.105 | 0.71793 | -0.18% | 0.97x |
| 12 | SKY/USD | 36.938 | 0.04449 | +0.11% | 0.54x |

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

- Persisted scans: 5718; predictions: 54790; observations: 3453018.
- Matured sampled outcomes across 1/6/24/48h: 167266; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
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

**Writer:** 52397773625 · **Generation:** 5718 · **Legacy run:** 52397773625
**Main quote time:** 2026-12-28T22:21:41.870539+00:00 · **Legacy report time:** 2026-12-28T22:22:05.258531+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 35.925 | 84.78 | -1.48% | 0.96x | WEAK 42/100 | VERY_HIGH 78/100 | Do nothing |
| 2 | MON/USD ⭐ | 0.0092 | 73.98 | +0.22% | 1.57x | STRONG 87/100 | HIGH 61/100 | Consider small entry |
| 3 | NIGHT/USD | 0.03995 | 65.30 | -0.27% | 3.59x | MODERATE 58/100 | HIGH 67/100 | Watch |
| 4 | ALGO/USD | 0.1053 | 62.16 | +0.31% | 0.98x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 5 | ZEC/USD | 801.25 | 50.89 | +0.02% | 0.25x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 6 | PUMP/USD | 0.00341 | 48.95 | -0.87% | 0.65x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | TRUMP/USD | 0.7547 | 46.50 | -0.01% | 0.53x | WEAK 28/100 | VERY_HIGH 81/100 | Do nothing |
| 8 | DGAI/USD | 0.71793 | 36.93 | -0.18% | 0.97x | WEAK 13/100 | VERY_HIGH 80/100 | Do nothing |
| 9 | PEARL/USD | 1.3586 | 35.34 | -0.36% | 0.65x | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | SKY/USD | 0.04449 | 32.91 | +0.11% | 0.54x | WEAK 36/100 | VERY_HIGH 75/100 | Watch |
| 11 | FARTCOIN/USD | 0.06645 | 31.73 | +0.11% | 0.31x | WEAK 31/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | JTO/USD | 0.16497 | 31.06 | -0.48% | 0.32x | WEAK 21/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.0092 | 78.38 | +0.22% | 1.57x | 5712 | STRONG 84/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
