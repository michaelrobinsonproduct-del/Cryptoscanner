# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T20:17:22.247697+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47696387329
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 421315f23ce526b926bdc9c5dee7ed50a90f4027 (atomic ledger/results publication)
**Ledger generation:** 3291 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0491262 | 113.149 | 99.603 | +10.42% | -0.29% | 2.65x | 0.8 | 2026-12-06T20:17:16.197340+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XBT/USD | 46664.3 | 112.483 | 99.014 | +8.45% | +0.21% | 2.24x | 2.0 | 2026-12-06T20:17:16.197340+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | LTC/USD | 34.18 | 112.421 | 95.658 | +6.02% | +0.35% | 3.65x | 2.9 | 2026-12-06T20:17:16.197340+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | TAO/USD | 157.8593 | 112.115 | 96.885 | +9.53% | +0.05% | 3.65x | 6.2 | 2026-12-06T20:17:16.197340+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 5 | QNT/USD | 120.19 | 111.138 | 94.141 | +7.54% | +0.40% | 17.22x | 5.8 | 2026-12-06T20:17:16.197340+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XRP/USD | 0.77808 | 108.752 | 93.616 | +5.56% | +0.77% | 2.13x | 0.6 | 2026-12-06T20:17:16.197340+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | INJ/USD | 5.368 | 107.849 | 96.271 | +10.02% | -0.68% | 2.61x | 7.5 | 2026-12-06T20:17:16.197340+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ETH/USD | 1449.8 | 102.724 | 99.966 | +9.18% | +0.16% | 1.20x | 0.1 | 2026-12-06T20:17:16.197340+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ADA/USD | 0.129025 | 101.070 | 93.103 | +5.71% | +0.12% | 1.73x | 3.7 | 2026-12-06T20:17:16.197340+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5924 | 99.124 | 93.336 | +5.60% | +0.22% | 1.47x | 1.7 | 2026-12-06T20:17:16.197340+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 11 | UNI/USD | 4.037 | 97.335 | 93.256 | +7.80% | +0.19% | 1.31x | 4.0 | 2026-12-06T20:17:16.197340+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 12 | SOL/USD | 62.08 | 94.815 | 99.195 | +9.78% | +0.24% | 0.44x | 1.6 | 2026-12-06T20:17:16.197340+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 99.966 | 1449.8 | +0.16% | 1.20x |
| 2 | XDG/USD | 99.603 | 0.0491262 | -0.29% | 2.65x |
| 3 | SOL/USD | 99.195 | 62.08 | +0.24% | 0.44x |
| 4 | XBT/USD | 99.014 | 46664.3 | +0.21% | 2.24x |
| 5 | TAO/USD | 96.885 | 157.8593 | +0.05% | 3.65x |
| 6 | INJ/USD | 96.271 | 5.368 | -0.68% | 2.61x |
| 7 | LTC/USD | 95.658 | 34.18 | +0.35% | 3.65x |
| 8 | QNT/USD | 94.141 | 120.19 | +0.40% | 17.22x |
| 9 | XRP/USD | 93.616 | 0.77808 | +0.77% | 2.13x |
| 10 | SUI/USD | 93.336 | 0.5924 | +0.22% | 1.47x |
| 11 | UNI/USD | 93.256 | 4.037 | +0.19% | 1.31x |
| 12 | ADA/USD | 93.103 | 0.129025 | +0.12% | 1.73x |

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

- Persisted scans: 3291; predictions: 30453; observations: 1995994.
- Matured sampled outcomes across 1/6/24/48h: 85704; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 583 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47696387329 · **Generation:** 3291 · **Legacy run:** 47696387329
**Main quote time:** 2026-12-06T20:17:22.247697+00:00 · **Legacy report time:** 2026-12-06T20:17:59.681527+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD | 0.0491262 | 113.15 | -0.29% | 2.65x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | XBT/USD ⭐ | 46664.3 | 112.48 | +0.21% | 2.24x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | LTC/USD ⭐ | 34.18 | 112.42 | +0.35% | 3.65x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | TAO/USD | 157.8593 | 112.11 | +0.05% | 3.65x | STRONG 95/100 | HIGH 55/100 | Watch |
| 5 | QNT/USD ⭐ | 120.19 | 111.14 | +0.40% | 17.22x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XRP/USD ⭐ | 0.77808 | 108.75 | +0.77% | 2.13x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | INJ/USD | 5.368 | 107.85 | -0.68% | 2.61x | STRONG 80/100 | HIGH 61/100 | Watch |
| 8 | ETH/USD ⭐ | 1449.8 | 102.72 | +0.16% | 1.20x | STRONG 85/100 | HIGH 62/100 | Watch |
| 9 | ADA/USD ⭐ | 0.129025 | 101.07 | +0.12% | 1.73x | STRONG 95/100 | HIGH 55/100 | Watch |
| 10 | SUI/USD ⭐ | 0.5924 | 99.12 | +0.22% | 1.47x | STRONG 100/100 | HIGH 55/100 | Watch |
| 11 | UNI/USD ⭐ | 4.037 | 97.34 | +0.19% | 1.31x | STRONG 94/100 | HIGH 55/100 | Watch |
| 12 | SOL/USD | 62.08 | 94.81 | +0.24% | 0.44x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1449.24 | 100.00 | +0.16% | 1.20x | 61765 | STRONG 85/100 | HIGH 62/100 | Watch |
| 2 | LTC/USD ⭐ | 34.18 | 100.00 | +0.35% | 3.65x | 18769 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 46658.5 | 100.00 | +0.21% | 2.24x | 197724 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.77737 | 100.00 | +0.77% | 2.13x | 48388 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SUI/USD ⭐ | 0.5924 | 99.16 | +0.22% | 1.47x | 13296 | STRONG 100/100 | HIGH 55/100 | Watch |
| 6 | QNT/USD ⭐ | 119.85 | 97.39 | +0.40% | 17.22x | 10219 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | ADA/USD ⭐ | 0.1291 | 94.32 | +0.12% | 1.73x | 13074 | STRONG 92/100 | HIGH 55/100 | Watch |
| 8 | UNI/USD ⭐ | 4.0388 | 91.54 | +0.19% | 1.31x | 11243 | STRONG 91/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XBT/USD, LTC/USD, QNT/USD, XRP/USD, ETH/USD, ADA/USD, SUI/USD, UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
