# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T18:43:11.147279+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46717314474
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 58b6fc9a06e80b686b110d8906f502d2869ebdd2 (atomic ledger/results publication)
**Ledger generation:** 2623 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.3207 | 117.221 | 93.766 | +5.84% | +1.69% | 2.62x | 4.2 | 2026-12-01T18:43:04.357349+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 25.357 | 100.801 | 76.652 | +4.03% | +1.83% | 3.05x | 9.1 | 2026-12-01T18:43:04.357349+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ZEC/USD | 874 | 100.799 | 78.494 | +3.67% | +2.08% | 2.19x | 4.5 | 2026-12-01T18:43:04.357349+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ENA/USD | 0.1091 | 98.540 | 81.553 | +5.11% | +1.02% | 2.19x | 9.2 | 2026-12-01T18:43:04.357349+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ADA/USD | 0.1511 | 88.689 | 69.360 | +2.67% | +0.87% | 3.49x | 0.1 | 2026-12-01T18:43:04.357349+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | SOL/USD | 73.59 | 84.260 | 64.943 | +1.52% | +0.86% | 2.66x | 1.4 | 2026-12-01T18:43:04.357349+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | ETH/USD | 1687.84 | 83.225 | 65.221 | +1.46% | +0.60% | 6.89x | 0.1 | 2026-12-01T18:43:04.357349+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | WLFI/USD | 0.01426 | 68.505 | 78.076 | +9.02% | -1.31% | 0.70x | 7.0 | 2026-12-01T18:43:04.357349+00:00 | Not calibrated | WEAK 39/100 | EXTREME 85/100 | Do nothing | WATCH |
| 9 | SUI/USD | 0.6851 | 68.074 | 70.172 | +2.38% | +0.90% | 0.34x | 2.9 | 2026-12-01T18:43:04.357349+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XBT/USD | 60680 | 66.917 | 68.418 | +1.92% | +0.46% | 0.62x | 0.0 | 2026-12-01T18:43:04.357349+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | HYPE/USD | 69.02 | 63.760 | 65.089 | +1.54% | +0.58% | 0.58x | 1.4 | 2026-12-01T18:43:04.357349+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | AAVE/USD | 98.6 | 61.215 | 61.639 | +3.07% | +0.67% | 0.62x | 1.0 | 2026-12-01T18:43:04.357349+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 93.766 | 3.3207 | +1.69% | 2.62x |
| 2 | ENA/USD | 81.553 | 0.1091 | +1.02% | 2.19x |
| 3 | ZEC/USD | 78.494 | 874 | +2.08% | 2.19x |
| 4 | WLFI/USD | 78.076 | 0.01426 | -1.31% | 0.70x |
| 5 | VVV/USD | 76.652 | 25.357 | +1.83% | 3.05x |
| 6 | SUI/USD | 70.172 | 0.6851 | +0.90% | 0.34x |
| 7 | ADA/USD | 69.360 | 0.1511 | +0.87% | 3.49x |
| 8 | XBT/USD | 68.418 | 60680 | +0.46% | 0.62x |
| 9 | ETH/USD | 65.221 | 1687.84 | +0.60% | 6.89x |
| 10 | HYPE/USD | 65.089 | 69.02 | +0.58% | 0.58x |
| 11 | SOL/USD | 64.943 | 73.59 | +0.86% | 2.66x |
| 12 | AAVE/USD | 61.639 | 98.6 | +0.67% | 0.62x |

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

- Persisted scans: 2623; predictions: 23672; observations: 1589989.
- Matured sampled outcomes across 1/6/24/48h: 63215; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 219 (sampled only; not a success-rate estimate).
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

**Writer:** 46717314474 · **Generation:** 2623 · **Legacy run:** 46717314474
**Main quote time:** 2026-12-01T18:43:11.147279+00:00 · **Legacy report time:** 2026-12-01T18:44:22.055222+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.3207 | 117.22 | +1.69% | 2.62x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 25.357 | 100.80 | +1.83% | 3.05x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD ⭐ | 874 | 100.80 | +2.08% | 2.19x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ENA/USD ⭐ | 0.1091 | 98.54 | +1.02% | 2.19x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ADA/USD ⭐ | 0.1511 | 88.69 | +0.87% | 3.49x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | SOL/USD | 73.59 | 84.26 | +0.86% | 2.66x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 7 | ETH/USD | 1687.84 | 83.22 | +0.60% | 6.89x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 8 | WLFI/USD | 0.01426 | 68.50 | -1.31% | 0.70x | WEAK 39/100 | EXTREME 85/100 | Do nothing |
| 9 | SUI/USD | 0.6851 | 68.07 | +0.90% | 0.34x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 10 | XBT/USD | 60680 | 66.92 | +0.46% | 0.62x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 11 | HYPE/USD | 69.02 | 63.76 | +0.58% | 0.58x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 12 | AAVE/USD | 98.6 | 61.21 | +0.67% | 0.62x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.323 | 100.00 | +1.69% | 2.62x | 19977 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 25.398 | 97.31 | +1.83% | 3.05x | 9136 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD ⭐ | 874.06 | 94.60 | +2.08% | 2.19x | 31090 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ENA/USD ⭐ | 0.1093 | 90.08 | +1.02% | 2.19x | 5123 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 5 | ADA/USD ⭐ | 0.151302 | 83.91 | +0.87% | 3.49x | 8084 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | QNT/USD | 144.61 | 80.09 | +0.73% | 1.79x | 5247 | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 7 | XLM/USD | 0.126597 | 77.59 | +0.70% | 1.21x | 7980 | STRONG 74/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NEAR/USD, VVV/USD, ZEC/USD, ENA/USD, ADA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
