# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T13:47:15.877619+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46893843343
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 63f95276b0de5645b90e9e132e79285a8c76db63 (atomic ledger/results publication)
**Ledger generation:** 2735 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SENT/USD | 0.027358 | 80.148 | 68.620 | +6.68% | +1.47% | 1.42x | 15.4 | 2026-12-02T13:47:07.629084+00:00 | Not calibrated | STRONG 80/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | QNT/USD | 150.81 | 76.542 | 74.015 | +5.17% | +0.61% | 0.95x | 2.0 | 2026-12-02T13:47:07.629084+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 3 | CC/USD | 0.07785 | 74.054 | 58.862 | +3.79% | +0.04% | 3.29x | 6.4 | 2026-12-02T13:47:07.629084+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 4 | LINK/USD | 8.98646 | 73.371 | 58.823 | +0.91% | -0.09% | 6.19x | 2.3 | 2026-12-02T13:47:07.629084+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XAUT/USD | 3663.6 | 66.756 | 47.590 | +2.07% | +0.83% | 3.05x | 0.5 | 2026-12-02T13:47:07.629084+00:00 | Not calibrated | STRONG 88/100 | HIGH 60/100 | Watch | WATCH |
| 6 | TRX/USD | 0.293079 | 65.278 | 50.153 | +1.67% | +0.02% | 2.89x | 0.3 | 2026-12-02T13:47:07.629084+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ADA/USD | 0.1495 | 62.897 | 53.618 | +0.85% | +0.02% | 1.92x | 2.1 | 2026-12-02T13:47:07.629084+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 8 | RARE/USD | 0.01121 | 62.248 | 72.170 | +8.00% | -0.54% | 0.28x | 8.9 | 2026-12-02T13:47:07.629084+00:00 | Not calibrated | WEAK 36/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | XDG/USD | 0.0593963 | 61.304 | 58.897 | +1.22% | +0.20% | 1.14x | 0.0 | 2026-12-02T13:47:07.629084+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SUI/USD | 0.6762 | 60.114 | 60.498 | +1.33% | +0.01% | 0.95x | 3.0 | 2026-12-02T13:47:07.629084+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 11 | USELESS/USD | 0.09313 | 58.832 | 42.217 | +0.71% | +0.32% | 8.51x | 2.1 | 2026-12-02T13:47:07.629084+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 12 | ETH/USD | 1678.34 | 56.728 | 62.001 | +1.00% | +0.01% | 0.47x | 0.1 | 2026-12-02T13:47:07.629084+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | QNT/USD | 74.015 | 150.81 | +0.61% | 0.95x |
| 2 | RARE/USD | 72.170 | 0.01121 | -0.54% | 0.28x |
| 3 | SENT/USD | 68.620 | 0.027358 | +1.47% | 1.42x |
| 4 | ETH/USD | 62.001 | 1678.34 | +0.01% | 0.47x |
| 5 | SUI/USD | 60.498 | 0.6762 | +0.01% | 0.95x |
| 6 | XDG/USD | 58.897 | 0.0593963 | +0.20% | 1.14x |
| 7 | CC/USD | 58.862 | 0.07785 | +0.04% | 3.29x |
| 8 | LINK/USD | 58.823 | 8.98646 | -0.09% | 6.19x |
| 9 | ADA/USD | 53.618 | 0.1495 | +0.02% | 1.92x |
| 10 | TRX/USD | 50.153 | 0.293079 | +0.02% | 2.89x |
| 11 | XAUT/USD | 47.590 | 3663.6 | +0.83% | 3.05x |
| 12 | USELESS/USD | 42.217 | 0.09313 | +0.32% | 8.51x |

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

- Persisted scans: 2735; predictions: 24886; observations: 1658421.
- Matured sampled outcomes across 1/6/24/48h: 68197; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 316 (sampled only; not a success-rate estimate).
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

**Writer:** 46893843343 · **Generation:** 2735 · **Legacy run:** 46893843343
**Main quote time:** 2026-12-02T13:47:15.877619+00:00 · **Legacy report time:** 2026-12-02T13:48:30.554111+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.027358 | 80.15 | +1.47% | 1.42x | STRONG 90/100 | VERY_HIGH 73/100 | Watch |
| 2 | QNT/USD | 150.81 | 76.54 | +0.61% | 0.95x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 3 | CC/USD | 0.07785 | 74.05 | +0.04% | 3.29x | STRONG 82/100 | HIGH 60/100 | Watch |
| 4 | LINK/USD | 8.98646 | 73.37 | -0.09% | 6.19x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 5 | XAUT/USD | 3663.6 | 66.76 | +0.83% | 3.05x | STRONG 88/100 | HIGH 60/100 | Watch |
| 6 | TRX/USD | 0.293079 | 65.28 | +0.02% | 2.89x | STRONG 78/100 | HIGH 55/100 | Watch |
| 7 | ADA/USD | 0.1495 | 62.90 | +0.02% | 1.92x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 8 | RARE/USD | 0.01121 | 62.25 | -0.54% | 0.28x | WEAK 36/100 | EXTREME 88/100 | Do nothing |
| 9 | XDG/USD ⭐ | 0.0593963 | 61.30 | +0.20% | 1.14x | STRONG 76/100 | HIGH 62/100 | Watch |
| 10 | SUI/USD | 0.6762 | 60.11 | +0.01% | 0.95x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 11 | USELESS/USD | 0.09313 | 58.83 | +0.32% | 8.51x | STRONG 84/100 | HIGH 55/100 | Watch |
| 12 | ETH/USD | 1678.34 | 56.73 | +0.01% | 0.47x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.027321 | 76.86 | +1.47% | 1.42x | 5647 | STRONG 93/100 | HIGH 67/100 | Watch |
| 2 | XDG/USD ⭐ | 0.0593698 | 64.41 | +0.20% | 1.14x | 6312 | STRONG 77/100 | HIGH 62/100 | Watch |
| 3 | BILL/USD | 0.004409 | 63.73 | +0.48% | 2.21x | 1947 | STRONG 82/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** SENT/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
