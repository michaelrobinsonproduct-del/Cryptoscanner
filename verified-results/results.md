# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T21:15:47.401340+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46745729324
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 4b9452b933f392dd2ad78114a0f2c93994238a8b (atomic ledger/results publication)
**Ledger generation:** 2638 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.2696 | 84.352 | 82.789 | +4.21% | -0.09% | 1.20x | 3.4 | 2026-12-01T21:15:38.654656+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 2 | ENA/USD | 0.1072 | 81.015 | 69.715 | +3.28% | -0.74% | 2.62x | 9.3 | 2026-12-01T21:15:38.654656+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SUI/USD | 0.6774 | 75.929 | 62.839 | +1.23% | -0.38% | 9.74x | 1.5 | 2026-12-01T21:15:38.654656+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.002944 | 75.831 | 83.939 | +5.03% | -0.44% | 0.41x | 10.2 | 2026-12-01T21:15:38.654656+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | SOL/USD | 73.23 | 74.560 | 61.463 | +1.02% | -0.38% | 3.27x | 1.4 | 2026-12-01T21:15:38.654656+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 6 | WLFI/USD | 0.01447 | 74.217 | 75.242 | +10.63% | -0.21% | 1.00x | 13.8 | 2026-12-01T21:15:38.654656+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | ETH/USD | 1676.19 | 73.098 | 60.319 | +0.76% | -0.44% | 2.94x | 0.1 | 2026-12-01T21:15:38.654656+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XBT/USD | 60194.5 | 70.816 | 62.710 | +1.10% | -0.33% | 1.97x | 0.0 | 2026-12-01T21:15:38.654656+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 9 | CAP/USD | 0.095674 | 69.991 | 69.376 | +6.44% | +0.58% | 0.77x | 17.0 | 2026-12-01T21:15:38.654656+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | XRP/USD | 0.95611 | 66.302 | 65.516 | +1.51% | -0.40% | 1.28x | 0.1 | 2026-12-01T21:15:38.654656+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 11 | BILL/USD | 0.00457 | 58.450 | 66.108 | +10.81% | -1.13% | 0.80x | 19.7 | 2026-12-01T21:15:38.654656+00:00 | Not calibrated | WEAK 29/100 | EXTREME 90/100 | Do nothing | WATCH |
| 12 | HYPE/USD | 68.16 | 58.147 | 56.223 | +0.28% | -0.13% | 1.26x | 1.5 | 2026-12-01T21:15:38.654656+00:00 | Not calibrated | WEAK 39/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 83.939 | 0.002944 | -0.44% | 0.41x |
| 2 | NEAR/USD | 82.789 | 3.2696 | -0.09% | 1.20x |
| 3 | WLFI/USD | 75.242 | 0.01447 | -0.21% | 1.00x |
| 4 | ENA/USD | 69.715 | 0.1072 | -0.74% | 2.62x |
| 5 | CAP/USD | 69.376 | 0.095674 | +0.58% | 0.77x |
| 6 | BILL/USD | 66.108 | 0.00457 | -1.13% | 0.80x |
| 7 | XRP/USD | 65.516 | 0.95611 | -0.40% | 1.28x |
| 8 | SUI/USD | 62.839 | 0.6774 | -0.38% | 9.74x |
| 9 | XBT/USD | 62.710 | 60194.5 | -0.33% | 1.97x |
| 10 | SOL/USD | 61.463 | 73.23 | -0.38% | 3.27x |
| 11 | ETH/USD | 60.319 | 1676.19 | -0.44% | 2.94x |
| 12 | HYPE/USD | 56.223 | 68.16 | -0.13% | 1.26x |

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

- Persisted scans: 2638; predictions: 23852; observations: 1599154.
- Matured sampled outcomes across 1/6/24/48h: 63912; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 247 (sampled only; not a success-rate estimate).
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

**Writer:** 46745729324 · **Generation:** 2638 · **Legacy run:** 46745729324
**Main quote time:** 2026-12-01T21:15:47.401340+00:00 · **Legacy report time:** 2026-12-01T21:16:58.580447+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 3.2696 | 84.35 | -0.09% | 1.20x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 2 | ENA/USD | 0.1072 | 81.01 | -0.74% | 2.62x | STRONG 71/100 | HIGH 61/100 | Watch |
| 3 | SUI/USD | 0.6774 | 75.93 | -0.38% | 9.74x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | PUMP/USD | 0.002944 | 75.83 | -0.44% | 0.41x | WEAK 38/100 | VERY_HIGH 82/100 | Watch |
| 5 | SOL/USD | 73.23 | 74.56 | -0.38% | 3.27x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 6 | WLFI/USD | 0.01447 | 74.22 | -0.21% | 1.00x | WEAK 42/100 | VERY_HIGH 74/100 | Watch |
| 7 | ETH/USD | 1676.19 | 73.10 | -0.44% | 2.94x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 8 | XBT/USD | 60194.5 | 70.82 | -0.33% | 1.97x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 9 | CAP/USD | 0.095674 | 69.99 | +0.58% | 0.77x | MODERATE 60/100 | VERY_HIGH 73/100 | Watch |
| 10 | XRP/USD | 0.95611 | 66.30 | -0.40% | 1.28x | WEAK 43/100 | HIGH 61/100 | Watch |
| 11 | BILL/USD | 0.00457 | 58.45 | -1.13% | 0.80x | WEAK 29/100 | EXTREME 90/100 | Do nothing |
| 12 | HYPE/USD | 68.16 | 58.15 | -0.13% | 1.26x | WEAK 39/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD | 1.7291 | 83.20 | +0.71% | 8.00x | 5526 | STRONG 92/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
