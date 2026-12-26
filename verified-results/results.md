# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T09:11:22.503405+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51925665678
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 67b761bba91d7e59e34069ba6e553c3dfed6cae3 (atomic ledger/results publication)
**Ledger generation:** 5460 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09116 | 58.460 | 56.646 | +2.76% | +0.29% | 1.04x | 4.4 | 2026-12-26T09:11:18.917423+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 2 | DGAI/USD | 0.71621 | 50.381 | 50.734 | +1.55% | +0.27% | 0.83x | 7.4 | 2026-12-26T09:11:18.917423+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 3 | CAP/USD | 0.106519 | 46.618 | 50.808 | +1.66% | -0.00% | 0.58x | 0.1 | 2026-12-26T09:11:18.917423+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | W/USD | 0.00651 | 46.161 | 40.853 | +2.44% | -0.21% | 1.64x | 13.8 | 2026-12-26T09:11:18.917423+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | DCR/USD | 7.659 | 44.678 | 30.458 | +0.71% | -0.16% | 2.71x | 10.5 | 2026-12-26T09:11:18.917423+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 79/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 56.646 | 0.09116 | +0.29% | 1.04x |
| 2 | CAP/USD | 50.808 | 0.106519 | -0.00% | 0.58x |
| 3 | DGAI/USD | 50.734 | 0.71621 | +0.27% | 0.83x |
| 4 | W/USD | 40.853 | 0.00651 | -0.21% | 1.64x |
| 5 | DCR/USD | 30.458 | 7.659 | -0.16% | 2.71x |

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

- Persisted scans: 5460; predictions: 52957; observations: 3297190.
- Matured sampled outcomes across 1/6/24/48h: 159142; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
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

**Writer:** 51925665678 · **Generation:** 5460 · **Legacy run:** 51925665678
**Main quote time:** 2026-12-26T09:11:22.503405+00:00 · **Legacy report time:** 2026-12-26T09:11:43.578174+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09116 | 58.46 | +0.29% | 1.04x | STRONG 74/100 | HIGH 62/100 | Watch |
| 2 | DGAI/USD | 0.71621 | 50.38 | +0.27% | 0.83x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 3 | CAP/USD | 0.106519 | 46.62 | -0.00% | 0.58x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | W/USD | 0.00651 | 46.16 | -0.21% | 1.64x | WEAK 38/100 | VERY_HIGH 79/100 | Watch |
| 5 | DCR/USD | 7.659 | 44.68 | -0.16% | 2.71x | MODERATE 47/100 | VERY_HIGH 79/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09122 | 62.67 | +0.29% | 1.04x | 10409 | STRONG 76/100 | HIGH 62/100 | Watch |

**Same-run overlap:** CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
