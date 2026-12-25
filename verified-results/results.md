# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T23:31:25.113643+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51863866545
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** df6214418fa6945ec33a43a3ad85d80dd586629b (atomic ledger/results publication)
**Ledger generation:** 5421 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 412.72 | 89.080 | 94.792 | +7.43% | -0.70% | 0.78x | 10.4 | 2026-12-25T23:31:19.166055+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | DGAI/USD | 0.71094 | 84.378 | 78.560 | +8.01% | +0.42% | 1.37x | 19.6 | 2026-12-25T23:31:19.166055+00:00 | Not calibrated | STRONG 82/100 | HIGH 61/100 | Watch | WATCH |
| 3 | CC/USD | 0.08805 | 80.684 | 82.545 | +6.73% | -0.62% | 1.12x | 3.4 | 2026-12-25T23:31:19.166055+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 4 | CAP/USD | 0.105564 | 75.274 | 79.931 | +10.14% | +0.27% | 0.40x | 6.1 | 2026-12-25T23:31:19.166055+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | TAO/USD | 172.4661 | 68.737 | 55.511 | +2.28% | -0.35% | 8.75x | 10.8 | 2026-12-25T23:31:19.166055+00:00 | Not calibrated | MODERATE 59/100 | HIGH 67/100 | Watch | WATCH |
| 6 | USELESS/USD | 0.1299 | 64.607 | 67.975 | +9.55% | -0.38% | 0.85x | 25.5 | 2026-12-25T23:31:19.166055+00:00 | Not calibrated | WEAK 27/100 | EXTREME 85/100 | Do nothing | WATCH |
| 7 | XRP/USD | 0.81757 | 63.276 | 61.036 | +0.88% | -0.31% | 1.38x | 0.2 | 2026-12-25T23:31:19.166055+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ETH/USD | 1587.95 | 63.275 | 66.788 | +1.76% | -0.35% | 0.83x | 1.1 | 2026-12-25T23:31:19.166055+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XBT/USD | 49841.4 | 61.475 | 64.361 | +1.34% | -0.29% | 0.86x | 0.0 | 2026-12-25T23:31:19.166055+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 10 | ZEC/USD | 812.55 | 56.790 | 56.393 | +0.54% | -0.77% | 1.42x | 4.8 | 2026-12-25T23:31:19.166055+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 11 | NIGHT/USD | 0.03771 | 54.574 | 64.065 | +3.86% | -0.32% | 0.21x | 2.7 | 2026-12-25T23:31:19.166055+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | NEAR/USD | 2.2542 | 53.885 | 47.238 | +0.42% | -0.40% | 1.87x | 0.4 | 2026-12-25T23:31:19.166055+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 94.792 | 412.72 | -0.70% | 0.78x |
| 2 | CC/USD | 82.545 | 0.08805 | -0.62% | 1.12x |
| 3 | CAP/USD | 79.931 | 0.105564 | +0.27% | 0.40x |
| 4 | DGAI/USD | 78.560 | 0.71094 | +0.42% | 1.37x |
| 5 | USELESS/USD | 67.975 | 0.1299 | -0.38% | 0.85x |
| 6 | ETH/USD | 66.788 | 1587.95 | -0.35% | 0.83x |
| 7 | XBT/USD | 64.361 | 49841.4 | -0.29% | 0.86x |
| 8 | NIGHT/USD | 64.065 | 0.03771 | -0.32% | 0.21x |
| 9 | XRP/USD | 61.036 | 0.81757 | -0.31% | 1.38x |
| 10 | ZEC/USD | 56.393 | 812.55 | -0.77% | 1.42x |
| 11 | TAO/USD | 55.511 | 172.4661 | -0.35% | 8.75x |
| 12 | NEAR/USD | 47.238 | 2.2542 | -0.40% | 1.87x |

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

- Persisted scans: 5421; predictions: 52723; observations: 3273673.
- Matured sampled outcomes across 1/6/24/48h: 157515; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51863866545 · **Generation:** 5421 · **Legacy run:** 51863866545
**Main quote time:** 2026-12-25T23:31:25.113643+00:00 · **Legacy report time:** 2026-12-25T23:31:55.461113+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 412.72 | 89.08 | -0.70% | 0.78x | MODERATE 45/100 | VERY_HIGH 74/100 | Watch |
| 2 | DGAI/USD ⭐ | 0.71094 | 84.38 | +0.42% | 1.37x | STRONG 92/100 | HIGH 61/100 | Watch |
| 3 | CC/USD | 0.08805 | 80.68 | -0.62% | 1.12x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 4 | CAP/USD | 0.105564 | 75.27 | +0.27% | 0.40x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 5 | TAO/USD | 172.4661 | 68.74 | -0.35% | 8.75x | MODERATE 59/100 | HIGH 67/100 | Watch |
| 6 | USELESS/USD | 0.1299 | 64.61 | -0.38% | 0.85x | WEAK 27/100 | EXTREME 85/100 | Do nothing |
| 7 | XRP/USD | 0.81757 | 63.28 | -0.31% | 1.38x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 8 | ETH/USD | 1587.95 | 63.27 | -0.35% | 0.83x | WEAK 37/100 | HIGH 68/100 | Watch |
| 9 | XBT/USD | 49841.4 | 61.47 | -0.29% | 0.86x | WEAK 36/100 | HIGH 68/100 | Watch |
| 10 | ZEC/USD | 812.55 | 56.79 | -0.77% | 1.42x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 11 | NIGHT/USD | 0.03771 | 54.57 | -0.32% | 0.21x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | NEAR/USD | 2.2542 | 53.89 | -0.40% | 1.87x | MODERATE 47/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.71109 | 80.75 | +0.42% | 1.37x | 40846 | STRONG 90/100 | HIGH 61/100 | Watch |

**Same-run overlap:** DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
