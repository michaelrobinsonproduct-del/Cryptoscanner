# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T22:21:33.798616+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49918353452
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 308e32891ec2037dddd53af6d6bd80f8e96e561c (atomic ledger/results publication)
**Ledger generation:** 4428 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 24.721 | 94.559 | 90.406 | +7.40% | +0.77% | 1.03x | 7.3 | 2026-12-16T22:21:25.208419+00:00 | Not calibrated | STRONG 82/100 | HIGH 62/100 | Watch | WATCH |
| 2 | FARTCOIN/USD | 0.06343 | 83.129 | 77.838 | +9.06% | +0.99% | 1.04x | 9.4 | 2026-12-16T22:21:25.208419+00:00 | Not calibrated | STRONG 77/100 | HIGH 62/100 | Watch | WATCH |
| 3 | TAO/USD | 149.0525 | 81.767 | 71.581 | +3.21% | +0.01% | 2.01x | 11.8 | 2026-12-16T22:21:25.208419+00:00 | Not calibrated | STRONG 81/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HYPE/USD | 62.57 | 80.297 | 60.295 | +0.87% | +1.00% | 5.05x | 1.6 | 2026-12-16T22:21:25.208419+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | AVAX/USD | 5.672 | 80.283 | 62.802 | +3.32% | +0.50% | 11.02x | 1.8 | 2026-12-16T22:21:25.208419+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | PEPE/USD | 3.575e-06 | 65.340 | 66.920 | +3.41% | +0.03% | 0.83x | 2.8 | 2026-12-16T22:21:25.208419+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ZEC/USD | 631.64 | 63.279 | 69.471 | +2.37% | -0.16% | 0.46x | 4.3 | 2026-12-16T22:21:25.208419+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | ENA/USD | 0.1002 | 63.007 | 67.534 | +3.94% | +0.30% | 0.40x | 10.0 | 2026-12-16T22:21:25.208419+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | FIL/USD | 0.3922 | 56.101 | 60.033 | +4.56% | +0.56% | 0.33x | 7.6 | 2026-12-16T22:21:25.208419+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | TRX/USD | 0.280806 | 41.120 | 46.610 | +0.74% | +0.04% | 0.43x | 0.0 | 2026-12-16T22:21:25.208419+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 90.406 | 24.721 | +0.77% | 1.03x |
| 2 | FARTCOIN/USD | 77.838 | 0.06343 | +0.99% | 1.04x |
| 3 | TAO/USD | 71.581 | 149.0525 | +0.01% | 2.01x |
| 4 | ZEC/USD | 69.471 | 631.64 | -0.16% | 0.46x |
| 5 | ENA/USD | 67.534 | 0.1002 | +0.30% | 0.40x |
| 6 | PEPE/USD | 66.920 | 3.575e-06 | +0.03% | 0.83x |
| 7 | AVAX/USD | 62.802 | 5.672 | +0.50% | 11.02x |
| 8 | HYPE/USD | 60.295 | 62.57 | +1.00% | 5.05x |
| 9 | FIL/USD | 60.033 | 0.3922 | +0.56% | 0.33x |
| 10 | TRX/USD | 46.610 | 0.280806 | +0.04% | 0.43x |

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

- Persisted scans: 4428; predictions: 43017; observations: 2676881.
- Matured sampled outcomes across 1/6/24/48h: 126655; gap abstentions: 40407. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49918353452 · **Generation:** 4428 · **Legacy run:** 49918353452
**Main quote time:** 2026-12-16T22:21:33.798616+00:00 · **Legacy report time:** 2026-12-16T22:22:03.725703+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 24.721 | 94.56 | +0.77% | 1.03x | STRONG 92/100 | HIGH 62/100 | Watch |
| 2 | FARTCOIN/USD ⭐ | 0.06343 | 83.13 | +0.99% | 1.04x | STRONG 87/100 | HIGH 62/100 | Watch |
| 3 | TAO/USD | 149.0525 | 81.77 | +0.01% | 2.01x | STRONG 81/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD | 62.57 | 80.30 | +1.00% | 5.05x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 5 | AVAX/USD ⭐ | 5.672 | 80.28 | +0.50% | 11.02x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | PEPE/USD | 3.575e-06 | 65.34 | +0.03% | 0.83x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 7 | ZEC/USD | 631.64 | 63.28 | -0.16% | 0.46x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 8 | ENA/USD | 0.1002 | 63.01 | +0.30% | 0.40x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 9 | FIL/USD | 0.3922 | 56.10 | +0.56% | 0.33x | MODERATE 58/100 | VERY_HIGH 75/100 | Watch |
| 10 | TRX/USD | 0.280806 | 41.12 | +0.04% | 0.43x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 24.721 | 84.29 | +0.77% | 1.03x | 11205 | STRONG 87/100 | HIGH 62/100 | Watch |
| 2 | FARTCOIN/USD ⭐ | 0.06371 | 77.67 | +0.99% | 1.04x | 3338 | STRONG 79/100 | HIGH 68/100 | Watch |
| 3 | TON/USD | 0.73 | 73.80 | +0.69% | 3.81x | 1695 | STRONG 82/100 | VERY_HIGH 72/100 | Watch |
| 4 | AVAX/USD ⭐ | 5.65 | 73.57 | +0.50% | 11.02x | 4078 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** VVV/USD, FARTCOIN/USD, AVAX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
