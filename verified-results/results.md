# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T13:47:01.509704+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52306811172
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b011d99e893d32e2e95eb921f90e7228c10ee2dc (atomic ledger/results publication)
**Ledger generation:** 5674 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 33.543 | 104.473 | 74.487 | +4.21% | +3.00% | 5.56x | 9.5 | 2026-12-28T13:46:56.673406+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | CAP/USD | 0.104115 | 67.436 | 46.697 | +2.83% | +1.15% | 3.67x | 21.4 | 2026-12-28T13:46:56.673406+00:00 | Not calibrated | STRONG 79/100 | HIGH 67/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10426 | 60.123 | 49.587 | +2.01% | +0.87% | 1.62x | 13.4 | 2026-12-28T13:46:56.673406+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 4 | AKE/USD | 0.00038216 | 55.350 | 56.456 | +8.08% | -3.22% | 2.73x | 39.7 | 2026-12-28T13:46:56.673406+00:00 | Not calibrated | WEAK 43/100 | EXTREME 89/100 | Do nothing | WATCH |
| 5 | RIVER/USD | 1.392 | 51.357 | 53.543 | +4.58% | +0.27% | 0.65x | 22.3 | 2026-12-28T13:46:56.673406+00:00 | Not calibrated | MODERATE 46/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | DGAI/USD | 0.71598 | 38.548 | 35.277 | +0.43% | +0.64% | 1.01x | 21.7 | 2026-12-28T13:46:56.673406+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 74.487 | 33.543 | +3.00% | 5.56x |
| 2 | AKE/USD | 56.456 | 0.00038216 | -3.22% | 2.73x |
| 3 | RIVER/USD | 53.543 | 1.392 | +0.27% | 0.65x |
| 4 | ALGO/USD | 49.587 | 0.10426 | +0.87% | 1.62x |
| 5 | CAP/USD | 46.697 | 0.104115 | +1.15% | 3.67x |
| 6 | DGAI/USD | 35.277 | 0.71598 | +0.64% | 1.01x |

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

- Persisted scans: 5674; predictions: 54462; observations: 3426405.
- Matured sampled outcomes across 1/6/24/48h: 166203; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52306811172 · **Generation:** 5674 · **Legacy run:** 52306811172
**Main quote time:** 2026-12-28T13:47:01.509704+00:00 · **Legacy report time:** 2026-12-28T13:47:31.037823+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 33.543 | 104.47 | +3.00% | 5.56x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CAP/USD ⭐ | 0.104115 | 67.44 | +1.15% | 3.67x | STRONG 89/100 | HIGH 67/100 | Consider small entry |
| 3 | ALGO/USD ⭐ | 0.10426 | 60.12 | +0.87% | 1.62x | STRONG 80/100 | HIGH 61/100 | Consider small entry |
| 4 | AKE/USD | 0.00038216 | 55.35 | -3.22% | 2.73x | WEAK 43/100 | EXTREME 89/100 | Do nothing |
| 5 | RIVER/USD | 1.392 | 51.36 | +0.27% | 0.65x | MODERATE 46/100 | EXTREME 87/100 | Do nothing |
| 6 | DGAI/USD ⭐ | 0.71598 | 38.55 | +0.64% | 1.01x | MODERATE 54/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 33.503 | 97.85 | +3.00% | 5.56x | 6272 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | CAP/USD ⭐ | 0.10396 | 70.08 | +1.15% | 3.67x | 5868 | STRONG 90/100 | HIGH 67/100 | Consider small entry |
| 3 | ALGO/USD ⭐ | 0.10425 | 58.39 | +0.87% | 1.62x | 5390 | STRONG 84/100 | HIGH 55/100 | Consider small entry |
| 4 | DGAI/USD ⭐ | 0.71615 | 37.27 | +0.64% | 1.01x | 42174 | MODERATE 59/100 | HIGH 68/100 | Watch |

**Same-run overlap:** VVV/USD, CAP/USD, ALGO/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
