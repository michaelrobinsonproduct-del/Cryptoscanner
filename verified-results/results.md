# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T04:55:42.322411+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47610083874
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 02146a98b8240afaa1499975a4fb0f7a2609b96f (atomic ledger/results publication)
**Ledger generation:** 3201 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1395.49 | 96.749 | 90.600 | +5.09% | +0.08% | 1.58x | 0.1 | 2026-12-06T04:55:33.573084+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XMR/USD | 259.8 | 90.123 | 89.506 | +4.96% | +0.31% | 0.91x | 0.4 | 2026-12-06T04:55:33.573084+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 3 | SOL/USD | 58.85 | 89.175 | 82.621 | +4.07% | +0.15% | 1.58x | 1.7 | 2026-12-06T04:55:33.573084+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 4 | HYPE/USD | 61.11 | 86.493 | 80.913 | +4.05% | -0.11% | 1.62x | 4.9 | 2026-12-06T04:55:33.573084+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PEAQ/USD | 0.02032 | 84.513 | 70.985 | +7.68% | -0.29% | 3.10x | 9.8 | 2026-12-06T04:55:33.573084+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0453829 | 84.342 | 68.926 | +2.01% | +0.10% | 2.49x | 0.2 | 2026-12-06T04:55:33.573084+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 7 | TAO/USD | 147.6916 | 83.195 | 66.836 | +2.47% | +0.27% | 2.77x | 10.9 | 2026-12-06T04:55:33.573084+00:00 | Not calibrated | STRONG 92/100 | HIGH 61/100 | Consider small entry | WATCH |
| 8 | XBT/USD | 44186 | 76.219 | 73.831 | +2.69% | +0.03% | 1.22x | 0.0 | 2026-12-06T04:55:33.573084+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 9 | PEPE/USD | 3.079e-06 | 75.900 | 64.564 | +2.43% | +0.82% | 1.72x | 6.5 | 2026-12-06T04:55:33.573084+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | LTC/USD | 32.9 | 75.612 | 66.290 | +2.05% | -0.27% | 2.07x | 6.1 | 2026-12-06T04:55:33.573084+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 11 | BNB/USD | 439.82 | 74.708 | 75.433 | +3.55% | +0.07% | 0.89x | 2.0 | 2026-12-06T04:55:33.573084+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 12 | UNI/USD | 3.8215 | 66.311 | 67.374 | +2.05% | +0.11% | 0.84x | 3.9 | 2026-12-06T04:55:33.573084+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 90.600 | 1395.49 | +0.08% | 1.58x |
| 2 | XMR/USD | 89.506 | 259.8 | +0.31% | 0.91x |
| 3 | SOL/USD | 82.621 | 58.85 | +0.15% | 1.58x |
| 4 | HYPE/USD | 80.913 | 61.11 | -0.11% | 1.62x |
| 5 | BNB/USD | 75.433 | 439.82 | +0.07% | 0.89x |
| 6 | XBT/USD | 73.831 | 44186 | +0.03% | 1.22x |
| 7 | PEAQ/USD | 70.985 | 0.02032 | -0.29% | 3.10x |
| 8 | XDG/USD | 68.926 | 0.0453829 | +0.10% | 2.49x |
| 9 | UNI/USD | 67.374 | 3.8215 | +0.11% | 0.84x |
| 10 | TAO/USD | 66.836 | 147.6916 | +0.27% | 2.77x |
| 11 | LTC/USD | 66.290 | 32.9 | -0.27% | 2.07x |
| 12 | PEPE/USD | 64.564 | 3.079e-06 | +0.82% | 1.72x |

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

- Persisted scans: 3201; predictions: 29373; observations: 1941353.
- Matured sampled outcomes across 1/6/24/48h: 82167; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 482 (sampled only; not a success-rate estimate).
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

**Writer:** 47610083874 · **Generation:** 3201 · **Legacy run:** 47610083874
**Main quote time:** 2026-12-06T04:55:42.322411+00:00 · **Legacy report time:** 2026-12-06T04:56:13.146252+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1395.49 | 96.75 | +0.08% | 1.58x | STRONG 93/100 | HIGH 55/100 | Watch |
| 2 | XMR/USD | 259.8 | 90.12 | +0.31% | 0.91x | STRONG 75/100 | HIGH 62/100 | Watch |
| 3 | SOL/USD ⭐ | 58.85 | 89.18 | +0.15% | 1.58x | STRONG 90/100 | HIGH 55/100 | Watch |
| 4 | HYPE/USD | 61.11 | 86.49 | -0.11% | 1.62x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 5 | PEAQ/USD | 0.02032 | 84.51 | -0.29% | 3.10x | STRONG 72/100 | VERY_HIGH 73/100 | Watch |
| 6 | XDG/USD ⭐ | 0.0453829 | 84.34 | +0.10% | 2.49x | STRONG 97/100 | HIGH 55/100 | Watch |
| 7 | TAO/USD ⭐ | 147.6916 | 83.19 | +0.27% | 2.77x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 8 | XBT/USD | 44186 | 76.22 | +0.03% | 1.22x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 9 | PEPE/USD | 3.079e-06 | 75.90 | +0.82% | 1.72x | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 10 | LTC/USD | 32.9 | 75.61 | -0.27% | 2.07x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 11 | BNB/USD | 439.82 | 74.71 | +0.07% | 0.89x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 12 | UNI/USD | 3.8215 | 66.31 | +0.11% | 0.84x | MODERATE 53/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1396.25 | 100.00 | +0.08% | 1.58x | 101623 | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | SOL/USD ⭐ | 58.92 | 99.38 | +0.15% | 1.58x | 78502 | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | XDG/USD ⭐ | 0.0453736 | 81.42 | +0.10% | 2.49x | 26131 | STRONG 96/100 | HIGH 55/100 | Watch |
| 4 | BCH/USD | 163.27 | 80.67 | +0.24% | 2.96x | 8012 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 5 | TAO/USD ⭐ | 147.6916 | 74.56 | +0.27% | 2.77x | 19828 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ETH/USD, SOL/USD, XDG/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
