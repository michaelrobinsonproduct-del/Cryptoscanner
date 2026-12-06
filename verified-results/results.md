# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T13:24:27.195818+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47654557014
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 7354c7065ecc1f4abd352feb867c8999a0825f5f (atomic ledger/results publication)
**Ledger generation:** 3249 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 4.0089 | 101.257 | 97.253 | +7.05% | -0.52% | 1.66x | 5.5 | 2026-12-06T13:24:21.318987+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ETH/USD | 1428.57 | 93.269 | 99.299 | +7.58% | -0.40% | 0.60x | 1.4 | 2026-12-06T13:24:21.318987+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | XBT/USD | 46515 | 92.884 | 99.989 | +8.10% | -0.27% | 0.42x | 0.0 | 2026-12-06T13:24:21.318987+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | AAVE/USD | 83.28 | 92.620 | 87.178 | +9.19% | -0.80% | 1.94x | 6.0 | 2026-12-06T13:24:21.318987+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 5 | INJ/USD | 5.389 | 91.684 | 96.285 | +10.45% | -0.97% | 1.02x | 7.4 | 2026-12-06T13:24:21.318987+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 6 | SOL/USD | 60.98 | 91.236 | 99.180 | +7.83% | -0.75% | 0.58x | 1.6 | 2026-12-06T13:24:21.318987+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | TAO/USD | 154.4505 | 91.127 | 95.716 | +7.16% | -0.33% | 0.71x | 8.6 | 2026-12-06T13:24:21.318987+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | HYPE/USD | 62.67 | 91.117 | 98.403 | +6.71% | -0.25% | 0.40x | 3.2 | 2026-12-06T13:24:21.318987+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0483671 | 90.745 | 97.320 | +8.71% | -0.85% | 0.77x | 5.4 | 2026-12-06T13:24:21.318987+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5935 | 86.726 | 94.708 | +5.79% | +0.10% | 0.15x | 1.7 | 2026-12-06T13:24:21.318987+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XRP/USD | 0.77524 | 86.594 | 90.595 | +5.18% | +0.05% | 0.57x | 1.3 | 2026-12-06T13:24:21.318987+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | BNB/USD | 455.25 | 80.271 | 88.559 | +7.18% | -0.21% | 0.27x | 5.3 | 2026-12-06T13:24:21.318987+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.989 | 46515 | -0.27% | 0.42x |
| 2 | ETH/USD | 99.299 | 1428.57 | -0.40% | 0.60x |
| 3 | SOL/USD | 99.180 | 60.98 | -0.75% | 0.58x |
| 4 | HYPE/USD | 98.403 | 62.67 | -0.25% | 0.40x |
| 5 | XDG/USD | 97.320 | 0.0483671 | -0.85% | 0.77x |
| 6 | UNI/USD | 97.253 | 4.0089 | -0.52% | 1.66x |
| 7 | INJ/USD | 96.285 | 5.389 | -0.97% | 1.02x |
| 8 | TAO/USD | 95.716 | 154.4505 | -0.33% | 0.71x |
| 9 | SUI/USD | 94.708 | 0.5935 | +0.10% | 0.15x |
| 10 | XRP/USD | 90.595 | 0.77524 | +0.05% | 0.57x |
| 11 | BNB/USD | 88.559 | 455.25 | -0.21% | 0.27x |
| 12 | AAVE/USD | 87.178 | 83.28 | -0.80% | 1.94x |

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

- Persisted scans: 3249; predictions: 29949; observations: 1970489.
- Matured sampled outcomes across 1/6/24/48h: 84036; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 529 (sampled only; not a success-rate estimate).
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

**Writer:** 47654557014 · **Generation:** 3249 · **Legacy run:** 47654557014
**Main quote time:** 2026-12-06T13:24:27.195818+00:00 · **Legacy report time:** 2026-12-06T13:25:01.694406+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD | 4.0089 | 101.26 | -0.52% | 1.66x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | ETH/USD | 1428.57 | 93.27 | -0.40% | 0.60x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 3 | XBT/USD | 46515 | 92.88 | -0.27% | 0.42x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 4 | AAVE/USD | 83.28 | 92.62 | -0.80% | 1.94x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 5 | INJ/USD | 5.389 | 91.68 | -0.97% | 1.02x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 6 | SOL/USD | 60.98 | 91.24 | -0.75% | 0.58x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 7 | TAO/USD | 154.4505 | 91.13 | -0.33% | 0.71x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 8 | HYPE/USD | 62.67 | 91.12 | -0.25% | 0.40x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 9 | XDG/USD | 0.0483671 | 90.75 | -0.85% | 0.77x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 10 | SUI/USD | 0.5935 | 86.73 | +0.10% | 0.15x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 11 | XRP/USD | 0.77524 | 86.59 | +0.05% | 0.57x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 12 | BNB/USD | 455.25 | 80.27 | -0.21% | 0.27x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BCH/USD | 175.25 | 87.50 | +0.40% | 1.26x | 7222 | STRONG 79/100 | HIGH 55/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
