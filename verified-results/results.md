# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T05:11:35.686197+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50446774991
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2f12358a277c4a153ec5d154363677913ede742e (atomic ledger/results publication)
**Ledger generation:** 4650 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 172.5364 | 110.540 | 88.790 | +5.06% | +1.35% | 3.48x | 3.3 | 2026-12-19T05:11:27.082869+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.03733 | 91.357 | 75.553 | +4.04% | +0.16% | 2.65x | 2.7 | 2026-12-19T05:11:27.082869+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SUI/USD | 0.6078 | 88.660 | 74.563 | +2.91% | -0.18% | 5.44x | 1.6 | 2026-12-19T05:11:27.082869+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 4 | LTC/USD | 42.79 | 83.301 | 69.584 | +2.42% | -0.26% | 3.03x | 4.7 | 2026-12-19T05:11:27.082869+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 5 | WLD/USD | 0.2587 | 82.061 | 76.967 | +10.27% | +2.12% | 0.45x | 11.6 | 2026-12-19T05:11:27.082869+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ETH/USD | 1552.45 | 77.876 | 72.461 | +2.50% | +0.03% | 1.53x | 0.1 | 2026-12-19T05:11:27.082869+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ADA/USD | 0.134496 | 77.541 | 69.483 | +2.59% | -0.11% | 1.86x | 0.1 | 2026-12-19T05:11:27.082869+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0492339 | 76.804 | 66.201 | +2.81% | +0.07% | 2.03x | 0.3 | 2026-12-19T05:11:27.082869+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XBT/USD | 46831 | 73.600 | 72.312 | +2.47% | +0.05% | 1.10x | 0.0 | 2026-12-19T05:11:27.082869+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.4276 | 72.131 | 75.033 | +3.13% | +0.11% | 0.65x | 3.7 | 2026-12-19T05:11:27.082869+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XRP/USD | 0.78981 | 71.065 | 72.899 | +2.57% | +0.12% | 0.76x | 0.1 | 2026-12-19T05:11:27.082869+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 12 | SOL/USD | 59.61 | 68.751 | 77.458 | +3.33% | +0.12% | 0.07x | 1.7 | 2026-12-19T05:11:27.082869+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 88.790 | 172.5364 | +1.35% | 3.48x |
| 2 | SOL/USD | 77.458 | 59.61 | +0.12% | 0.07x |
| 3 | WLD/USD | 76.967 | 0.2587 | +2.12% | 0.45x |
| 4 | NIGHT/USD | 75.553 | 0.03733 | +0.16% | 2.65x |
| 5 | NEAR/USD | 75.033 | 2.4276 | +0.11% | 0.65x |
| 6 | SUI/USD | 74.563 | 0.6078 | -0.18% | 5.44x |
| 7 | XRP/USD | 72.899 | 0.78981 | +0.12% | 0.76x |
| 8 | ETH/USD | 72.461 | 1552.45 | +0.03% | 1.53x |
| 9 | XBT/USD | 72.312 | 46831 | +0.05% | 1.10x |
| 10 | LTC/USD | 69.584 | 42.79 | -0.26% | 3.03x |
| 11 | ADA/USD | 69.483 | 0.134496 | -0.11% | 1.86x |
| 12 | XDG/USD | 66.201 | 0.0492339 | +0.07% | 2.03x |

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

- Persisted scans: 4650; predictions: 45664; observations: 2810039.
- Matured sampled outcomes across 1/6/24/48h: 135298; gap abstentions: 43461. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50446774991 · **Generation:** 4650 · **Legacy run:** 50446774991
**Main quote time:** 2026-12-19T05:11:35.686197+00:00 · **Legacy report time:** 2026-12-19T05:12:02.197572+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 172.5364 | 110.54 | +1.35% | 3.48x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.03733 | 91.36 | +0.16% | 2.65x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | SUI/USD | 0.6078 | 88.66 | -0.18% | 5.44x | STRONG 74/100 | HIGH 61/100 | Watch |
| 4 | LTC/USD | 42.79 | 83.30 | -0.26% | 3.03x | STRONG 72/100 | HIGH 61/100 | Watch |
| 5 | WLD/USD | 0.2587 | 82.06 | +2.12% | 0.45x | MODERATE 66/100 | VERY_HIGH 76/100 | Watch |
| 6 | ETH/USD | 1552.45 | 77.88 | +0.03% | 1.53x | STRONG 74/100 | HIGH 55/100 | Watch |
| 7 | ADA/USD | 0.134496 | 77.54 | -0.11% | 1.86x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 8 | XDG/USD ⭐ | 0.0492339 | 76.80 | +0.07% | 2.03x | STRONG 93/100 | HIGH 55/100 | Watch |
| 9 | XBT/USD ⭐ | 46831 | 73.60 | +0.05% | 1.10x | STRONG 72/100 | HIGH 62/100 | Watch |
| 10 | NEAR/USD | 2.4276 | 72.13 | +0.11% | 0.65x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 11 | XRP/USD | 0.78981 | 71.07 | +0.12% | 0.76x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 12 | SOL/USD | 59.61 | 68.75 | +0.12% | 0.07x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 172.5364 | 100.00 | +1.35% | 3.48x | 10074 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.03728 | 96.68 | +0.16% | 2.65x | 19117 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | XDG/USD ⭐ | 0.04924 | 83.93 | +0.07% | 2.03x | 8019 | STRONG 97/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD ⭐ | 46818.8 | 81.90 | +0.05% | 1.10x | 177190 | STRONG 76/100 | HIGH 62/100 | Watch |

**Same-run overlap:** TAO/USD, NIGHT/USD, XDG/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
