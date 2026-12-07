# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T08:43:14.626713+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47782396791
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** d721213092e1d6a88888ab108a0630ce1edbd656 (atomic ledger/results publication)
**Ledger generation:** 3366 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.743e-06 | 110.197 | 93.312 | +6.67% | +0.38% | 2.83x | 13.4 | 2026-12-07T08:43:07.553166+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1499.73 | 105.211 | 88.741 | +4.82% | +0.37% | 2.46x | 0.1 | 2026-12-07T08:43:07.553166+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SUI/USD | 0.603 | 92.545 | 72.911 | +2.80% | +1.07% | 2.43x | 3.3 | 2026-12-07T08:43:07.553166+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XRP/USD | 0.8058 | 91.376 | 87.562 | +4.76% | +1.66% | 0.55x | 1.5 | 2026-12-07T08:43:07.553166+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SOL/USD | 62.61 | 88.007 | 70.914 | +2.39% | +0.90% | 2.26x | 1.6 | 2026-12-07T08:43:07.553166+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | ADA/USD | 0.13163 | 87.270 | 68.134 | +2.13% | +0.83% | 11.20x | 3.5 | 2026-12-07T08:43:07.553166+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | TAO/USD | 161.1816 | 87.215 | 77.080 | +3.88% | +1.26% | 1.38x | 10.1 | 2026-12-07T08:43:07.553166+00:00 | Not calibrated | STRONG 84/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XBT/USD | 48337 | 86.575 | 84.435 | +4.21% | +0.66% | 0.88x | 0.0 | 2026-12-07T08:43:07.553166+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 9 | LTC/USD | 35.61 | 78.451 | 70.963 | +2.68% | +1.13% | 1.18x | 5.6 | 2026-12-07T08:43:07.553166+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 10 | VVV/USD | 24.487 | 76.029 | 76.435 | +4.35% | -0.07% | 1.00x | 5.7 | 2026-12-07T08:43:07.553166+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0505792 | 75.032 | 74.123 | +3.23% | +1.11% | 0.53x | 6.9 | 2026-12-07T08:43:07.553166+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XMR/USD | 310.21 | 73.325 | 79.895 | +4.02% | -0.36% | 0.52x | 6.4 | 2026-12-07T08:43:07.553166+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 93.312 | 3.743e-06 | +0.38% | 2.83x |
| 2 | ETH/USD | 88.741 | 1499.73 | +0.37% | 2.46x |
| 3 | XRP/USD | 87.562 | 0.8058 | +1.66% | 0.55x |
| 4 | XBT/USD | 84.435 | 48337 | +0.66% | 0.88x |
| 5 | XMR/USD | 79.895 | 310.21 | -0.36% | 0.52x |
| 6 | TAO/USD | 77.080 | 161.1816 | +1.26% | 1.38x |
| 7 | VVV/USD | 76.435 | 24.487 | -0.07% | 1.00x |
| 8 | XDG/USD | 74.123 | 0.0505792 | +1.11% | 0.53x |
| 9 | SUI/USD | 72.911 | 0.603 | +1.07% | 2.43x |
| 10 | LTC/USD | 70.963 | 35.61 | +1.13% | 1.18x |
| 11 | SOL/USD | 70.914 | 62.61 | +0.90% | 2.26x |
| 12 | ADA/USD | 68.134 | 0.13163 | +0.83% | 11.20x |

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

- Persisted scans: 3366; predictions: 31316; observations: 2041592.
- Matured sampled outcomes across 1/6/24/48h: 88697; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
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

**Writer:** 47782396791 · **Generation:** 3366 · **Legacy run:** 47782396791
**Main quote time:** 2026-12-07T08:43:14.626713+00:00 · **Legacy report time:** 2026-12-07T08:43:56.120670+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.743e-06 | 110.20 | +0.38% | 2.83x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1499.73 | 105.21 | +0.37% | 2.46x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SUI/USD ⭐ | 0.603 | 92.55 | +1.07% | 2.43x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD | 0.8058 | 91.38 | +1.66% | 0.55x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 5 | SOL/USD ⭐ | 62.61 | 88.01 | +0.90% | 2.26x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | ADA/USD | 0.13163 | 87.27 | +0.83% | 11.20x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 7 | TAO/USD ⭐ | 161.1816 | 87.21 | +1.26% | 1.38x | STRONG 94/100 | HIGH 61/100 | Watch |
| 8 | XBT/USD | 48337 | 86.58 | +0.66% | 0.88x | STRONG 73/100 | HIGH 62/100 | Watch |
| 9 | LTC/USD | 35.61 | 78.45 | +1.13% | 1.18x | STRONG 74/100 | HIGH 62/100 | Watch |
| 10 | VVV/USD | 24.487 | 76.03 | -0.07% | 1.00x | WEAK 43/100 | HIGH 68/100 | Watch |
| 11 | XDG/USD | 0.0505792 | 75.03 | +1.11% | 0.53x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 12 | XMR/USD | 310.21 | 73.33 | -0.36% | 0.52x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1500.47 | 100.00 | +0.37% | 2.46x | 56303 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 3.749e-06 | 93.44 | +0.38% | 2.83x | 11103 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | TAO/USD ⭐ | 160.8756 | 92.59 | +1.26% | 1.38x | 10979 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | SUI/USD ⭐ | 0.6029 | 87.64 | +1.07% | 2.43x | 11668 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SOL/USD ⭐ | 62.67 | 86.38 | +0.90% | 2.26x | 51331 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | NIGHT/USD | 0.04668 | 78.42 | +0.76% | 1.06x | 20036 | STRONG 74/100 | HIGH 62/100 | Watch |

**Same-run overlap:** PEPE/USD, ETH/USD, SUI/USD, SOL/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
