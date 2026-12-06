# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T14:47:05.974079+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47662652401
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** a52749fb0d74ce99f81faef6e3544e32dd2a1c33 (atomic ledger/results publication)
**Ledger generation:** 3258 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 4.0315 | 113.251 | 97.023 | +7.66% | +0.25% | 5.22x | 6.0 | 2026-12-06T14:47:00.066895+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 62.58 | 109.889 | 97.602 | +6.56% | +1.05% | 1.71x | 4.8 | 2026-12-06T14:47:00.066895+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XDG/USD | 0.0484065 | 102.877 | 98.027 | +8.80% | +0.72% | 1.13x | 3.9 | 2026-12-06T14:47:00.066895+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 4 | SOL/USD | 60.96 | 100.350 | 99.180 | +7.80% | +0.64% | 0.80x | 1.6 | 2026-12-06T14:47:00.066895+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ETH/USD | 1430.01 | 99.487 | 99.336 | +7.69% | +0.53% | 0.75x | 1.3 | 2026-12-06T14:47:00.066895+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XBT/USD | 46061 | 97.544 | 98.100 | +7.05% | +0.76% | 0.57x | 3.8 | 2026-12-06T14:47:00.066895+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | TAO/USD | 153.7592 | 96.480 | 95.847 | +6.68% | +0.64% | 0.74x | 8.3 | 2026-12-06T14:47:00.066895+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | INJ/USD | 5.408 | 92.818 | 97.226 | +10.84% | +0.74% | 0.19x | 5.5 | 2026-12-06T14:47:00.066895+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XRP/USD | 0.77164 | 92.665 | 87.368 | +4.69% | +0.75% | 1.16x | 0.9 | 2026-12-06T14:47:00.066895+00:00 | Not calibrated | STRONG 81/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5928 | 92.117 | 92.148 | +5.67% | +0.51% | 0.74x | 5.1 | 2026-12-06T14:47:00.066895+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | BNB/USD | 453.81 | 91.459 | 88.881 | +6.84% | +0.74% | 0.89x | 4.2 | 2026-12-06T14:47:00.066895+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 12 | ADA/USD | 0.126777 | 90.204 | 79.939 | +3.87% | +0.14% | 1.96x | 4.3 | 2026-12-06T14:47:00.066895+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 99.336 | 1430.01 | +0.53% | 0.75x |
| 2 | SOL/USD | 99.180 | 60.96 | +0.64% | 0.80x |
| 3 | XBT/USD | 98.100 | 46061 | +0.76% | 0.57x |
| 4 | XDG/USD | 98.027 | 0.0484065 | +0.72% | 1.13x |
| 5 | HYPE/USD | 97.602 | 62.58 | +1.05% | 1.71x |
| 6 | INJ/USD | 97.226 | 5.408 | +0.74% | 0.19x |
| 7 | UNI/USD | 97.023 | 4.0315 | +0.25% | 5.22x |
| 8 | TAO/USD | 95.847 | 153.7592 | +0.64% | 0.74x |
| 9 | SUI/USD | 92.148 | 0.5928 | +0.51% | 0.74x |
| 10 | BNB/USD | 88.881 | 453.81 | +0.74% | 0.89x |
| 11 | XRP/USD | 87.368 | 0.77164 | +0.75% | 1.16x |
| 12 | ADA/USD | 79.939 | 0.126777 | +0.14% | 1.96x |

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

- Persisted scans: 3258; predictions: 30057; observations: 1975952.
- Matured sampled outcomes across 1/6/24/48h: 84360; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 540 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47662652401 · **Generation:** 3258 · **Legacy run:** 47662652401
**Main quote time:** 2026-12-06T14:47:05.974079+00:00 · **Legacy report time:** 2026-12-06T14:47:42.133339+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.0315 | 113.25 | +0.25% | 5.22x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 62.58 | 109.89 | +1.05% | 1.71x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XDG/USD ⭐ | 0.0484065 | 102.88 | +0.72% | 1.13x | STRONG 95/100 | HIGH 62/100 | Watch |
| 4 | SOL/USD | 60.96 | 100.35 | +0.64% | 0.80x | STRONG 80/100 | HIGH 62/100 | Watch |
| 5 | ETH/USD | 1430.01 | 99.49 | +0.53% | 0.75x | STRONG 80/100 | HIGH 62/100 | Watch |
| 6 | XBT/USD | 46061 | 97.54 | +0.76% | 0.57x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 7 | TAO/USD | 153.7592 | 96.48 | +0.64% | 0.74x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 8 | INJ/USD | 5.408 | 92.82 | +0.74% | 0.19x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 9 | XRP/USD ⭐ | 0.77164 | 92.67 | +0.75% | 1.16x | STRONG 91/100 | HIGH 62/100 | Watch |
| 10 | SUI/USD | 0.5928 | 92.12 | +0.51% | 0.74x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 11 | BNB/USD | 453.81 | 91.46 | +0.74% | 0.89x | STRONG 76/100 | HIGH 62/100 | Watch |
| 12 | ADA/USD | 0.126777 | 90.20 | +0.14% | 1.96x | STRONG 80/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.048391 | 100.00 | +0.72% | 1.13x | 19870 | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | XRP/USD ⭐ | 0.77092 | 100.00 | +0.75% | 1.16x | 58895 | STRONG 95/100 | HIGH 62/100 | Watch |
| 3 | HYPE/USD ⭐ | 62.51 | 96.35 | +1.05% | 1.71x | 35593 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | UNI/USD ⭐ | 4.0303 | 93.74 | +0.25% | 5.22x | 15136 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | STRK/USD | 0.06609 | 91.16 | +1.65% | 1.31x | 33888 | STRONG 81/100 | HIGH 67/100 | Watch |
| 6 | DOT/USD | 0.5308 | 90.09 | +0.80% | 1.78x | 15825 | STRONG 90/100 | HIGH 60/100 | Consider small entry |
| 7 | QNT/USD | 116.48 | 86.02 | +0.21% | 1.38x | 10741 | STRONG 88/100 | HIGH 55/100 | Watch |

**Same-run overlap:** UNI/USD, HYPE/USD, XDG/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
