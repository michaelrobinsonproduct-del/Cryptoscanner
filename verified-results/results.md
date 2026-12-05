# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T17:15:25.216412+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47546178957
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** a70a1fa90999a6c63b8249025c6f75bb9a91884b (atomic ledger/results publication)
**Ledger generation:** 3147 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 12s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 23.378 | 115.138 | 93.594 | +8.14% | +1.31% | 5.67x | 12.8 | 2026-12-05T17:15:12.993963+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | XLM/USD | 0.10727 | 89.928 | 76.753 | +3.40% | -0.36% | 2.70x | 4.1 | 2026-12-05T17:15:12.993963+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ASTER/USD | 0.3813 | 82.187 | 79.354 | +12.00% | +0.54% | 1.01x | 13.7 | 2026-12-05T17:15:12.993963+00:00 | Not calibrated | STRONG 71/100 | HIGH 68/100 | Watch | WATCH |
| 4 | HBAR/USD | 0.04528 | 82.167 | 71.722 | +2.86% | +0.04% | 2.02x | 6.6 | 2026-12-05T17:15:12.993963+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 5 | PEPE/USD | 2.902e-06 | 75.053 | 76.839 | +4.35% | -0.07% | 0.86x | 17.2 | 2026-12-05T17:15:12.993963+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | CT/USD | 0.1361 | 72.035 | 73.148 | +9.67% | +0.07% | 0.85x | 7.4 | 2026-12-05T17:15:12.993963+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |
| 7 | TON/USD | 0.757 | 71.142 | 73.618 | +10.19% | +0.40% | 0.55x | 26.5 | 2026-12-05T17:15:12.993963+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | CC/USD | 0.06528 | 69.769 | 54.474 | +1.13% | +0.09% | 2.48x | 7.7 | 2026-12-05T17:15:12.993963+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 9 | SKY/USD | 0.04189 | 68.978 | 62.922 | +4.72% | +0.41% | 1.40x | 11.9 | 2026-12-05T17:15:12.993963+00:00 | Not calibrated | STRONG 74/100 | HIGH 66/100 | Watch | WATCH |
| 10 | ENA/USD | 0.0862 | 62.498 | 59.082 | +1.41% | +0.35% | 1.17x | 11.6 | 2026-12-05T17:15:12.993963+00:00 | Not calibrated | MODERATE 61/100 | HIGH 68/100 | Watch | WATCH |
| 11 | TRUMP/USD | 0.7172 | 61.984 | 60.621 | +4.06% | +0.42% | 0.93x | 8.3 | 2026-12-05T17:15:12.993963+00:00 | Not calibrated | MODERATE 61/100 | HIGH 67/100 | Watch | WATCH |
| 12 | BILL/USD | 0.003345 | 56.885 | 62.753 | +5.19% | -0.95% | 0.89x | 12.0 | 2026-12-05T17:15:12.993963+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 93.594 | 23.378 | +1.31% | 5.67x |
| 2 | ASTER/USD | 79.354 | 0.3813 | +0.54% | 1.01x |
| 3 | PEPE/USD | 76.839 | 2.902e-06 | -0.07% | 0.86x |
| 4 | XLM/USD | 76.753 | 0.10727 | -0.36% | 2.70x |
| 5 | TON/USD | 73.618 | 0.757 | +0.40% | 0.55x |
| 6 | CT/USD | 73.148 | 0.1361 | +0.07% | 0.85x |
| 7 | HBAR/USD | 71.722 | 0.04528 | +0.04% | 2.02x |
| 8 | SKY/USD | 62.922 | 0.04189 | +0.41% | 1.40x |
| 9 | BILL/USD | 62.753 | 0.003345 | -0.95% | 0.89x |
| 10 | TRUMP/USD | 60.621 | 0.7172 | +0.42% | 0.93x |
| 11 | ENA/USD | 59.082 | 0.0862 | +0.35% | 1.17x |
| 12 | CC/USD | 54.474 | 0.06528 | +0.09% | 2.48x |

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

- Persisted scans: 3147; predictions: 28729; observations: 1908575.
- Matured sampled outcomes across 1/6/24/48h: 79724; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 423 (sampled only; not a success-rate estimate).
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

**Writer:** 47546178957 · **Generation:** 3147 · **Legacy run:** 47546178957
**Main quote time:** 2026-12-05T17:15:25.216412+00:00 · **Legacy report time:** 2026-12-05T17:15:53.765930+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 23.378 | 115.14 | +1.31% | 5.67x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | XLM/USD | 0.10727 | 89.93 | -0.36% | 2.70x | STRONG 75/100 | HIGH 61/100 | Watch |
| 3 | ASTER/USD ⭐ | 0.3813 | 82.19 | +0.54% | 1.01x | STRONG 81/100 | HIGH 68/100 | Watch |
| 4 | HBAR/USD | 0.04528 | 82.17 | +0.04% | 2.02x | STRONG 86/100 | HIGH 55/100 | Watch |
| 5 | PEPE/USD | 2.902e-06 | 75.05 | -0.07% | 0.86x | WEAK 38/100 | VERY_HIGH 74/100 | Watch |
| 6 | CT/USD | 0.1361 | 72.03 | +0.07% | 0.85x | MODERATE 56/100 | HIGH 67/100 | Watch |
| 7 | TON/USD | 0.757 | 71.14 | +0.40% | 0.55x | MODERATE 56/100 | VERY_HIGH 82/100 | Watch |
| 8 | CC/USD | 0.06528 | 69.77 | +0.09% | 2.48x | STRONG 80/100 | HIGH 55/100 | Watch |
| 9 | SKY/USD ⭐ | 0.04189 | 68.98 | +0.41% | 1.40x | STRONG 84/100 | HIGH 66/100 | Watch |
| 10 | ENA/USD | 0.0862 | 62.50 | +0.35% | 1.17x | MODERATE 61/100 | HIGH 68/100 | Watch |
| 11 | TRUMP/USD | 0.7172 | 61.98 | +0.42% | 0.93x | MODERATE 61/100 | HIGH 67/100 | Watch |
| 12 | BILL/USD | 0.003345 | 56.88 | -0.95% | 0.89x | WEAK 28/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 23.404 | 96.93 | +1.31% | 5.67x | 18946 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ASTER/USD ⭐ | 0.3813 | 78.38 | +0.54% | 1.01x | 8653 | STRONG 79/100 | HIGH 68/100 | Watch |
| 3 | SKY/USD ⭐ | 0.04189 | 76.32 | +0.41% | 1.40x | 7092 | STRONG 88/100 | HIGH 66/100 | Watch |

**Same-run overlap:** VVV/USD, ASTER/USD, SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
