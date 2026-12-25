# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T02:40:41.439692+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51710316893
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f652c74528e7aedc004252195e95881c1456cae5 (atomic ledger/results publication)
**Ledger generation:** 5335 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03748 | 74.031 | 66.833 | +3.22% | +1.19% | 1.13x | 8.0 | 2026-12-25T02:40:33.772231+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 2 | BMT/USD | 0.01697 | 71.546 | 61.767 | +6.80% | -0.41% | 2.18x | 29.5 | 2026-12-25T02:40:33.772231+00:00 | Not calibrated | MODERATE 56/100 | EXTREME 85/100 | Do nothing | WATCH |
| 3 | SOL/USD | 61.52 | 62.927 | 57.962 | +0.54% | +0.21% | 1.39x | 1.6 | 2026-12-25T02:40:33.772231+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 4 | UNI/USD | 4.5055 | 61.607 | 44.614 | +1.27% | +0.40% | 2.86x | 6.7 | 2026-12-25T02:40:33.772231+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 5 | BAT/USD | 0.06692 | 59.318 | 66.009 | +6.85% | +0.41% | 0.13x | 22.4 | 2026-12-25T02:40:33.772231+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | ETH/USD | 1567.62 | 58.470 | 57.309 | +0.46% | +0.04% | 1.09x | 1.9 | 2026-12-25T02:40:33.772231+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XMR/USD | 390.15 | 57.426 | 62.966 | +1.56% | +0.13% | 0.38x | 5.9 | 2026-12-25T02:40:33.772231+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | DOT/USD | 0.562 | 53.846 | 38.221 | +0.54% | +0.12% | 41.03x | 1.8 | 2026-12-25T02:40:33.772231+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 9 | XRP/USD | 0.81529 | 52.470 | 58.760 | +0.60% | +0.12% | 0.31x | 0.9 | 2026-12-25T02:40:33.772231+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XBT/USD | 49513.3 | 52.002 | 59.691 | +0.67% | +0.28% | 0.09x | 0.0 | 2026-12-25T02:40:33.772231+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | NEAR/USD | 2.2628 | 50.968 | 58.214 | +0.81% | -0.04% | 0.30x | 4.9 | 2026-12-25T02:40:33.772231+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | LINK/USD | 7.95103 | 49.545 | 56.047 | +0.36% | +0.02% | 0.34x | 2.6 | 2026-12-25T02:40:33.772231+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 66.833 | 0.03748 | +1.19% | 1.13x |
| 2 | BAT/USD | 66.009 | 0.06692 | +0.41% | 0.13x |
| 3 | XMR/USD | 62.966 | 390.15 | +0.13% | 0.38x |
| 4 | BMT/USD | 61.767 | 0.01697 | -0.41% | 2.18x |
| 5 | XBT/USD | 59.691 | 49513.3 | +0.28% | 0.09x |
| 6 | XRP/USD | 58.760 | 0.81529 | +0.12% | 0.31x |
| 7 | NEAR/USD | 58.214 | 2.2628 | -0.04% | 0.30x |
| 8 | SOL/USD | 57.962 | 61.52 | +0.21% | 1.39x |
| 9 | ETH/USD | 57.309 | 1567.62 | +0.04% | 1.09x |
| 10 | LINK/USD | 56.047 | 7.95103 | +0.02% | 0.34x |
| 11 | UNI/USD | 44.614 | 4.5055 | +0.40% | 2.86x |
| 12 | DOT/USD | 38.221 | 0.562 | +0.12% | 41.03x |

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

- Persisted scans: 5335; predictions: 51730; observations: 3221815.
- Matured sampled outcomes across 1/6/24/48h: 153725; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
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

**Writer:** 51710316893 · **Generation:** 5335 · **Legacy run:** 51710316893
**Main quote time:** 2026-12-25T02:40:41.439692+00:00 · **Legacy report time:** 2026-12-25T02:41:06.233865+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03748 | 74.03 | +1.19% | 1.13x | STRONG 82/100 | HIGH 62/100 | Watch |
| 2 | BMT/USD | 0.01697 | 71.55 | -0.41% | 2.18x | MODERATE 56/100 | EXTREME 85/100 | Do nothing |
| 3 | SOL/USD ⭐ | 61.52 | 62.93 | +0.21% | 1.39x | STRONG 86/100 | HIGH 55/100 | Watch |
| 4 | UNI/USD | 4.5055 | 61.61 | +0.40% | 2.86x | STRONG 86/100 | HIGH 55/100 | Watch |
| 5 | BAT/USD | 0.06692 | 59.32 | +0.41% | 0.13x | MODERATE 50/100 | EXTREME 87/100 | Do nothing |
| 6 | ETH/USD | 1567.62 | 58.47 | +0.04% | 1.09x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 7 | XMR/USD | 390.15 | 57.43 | +0.13% | 0.38x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 8 | DOT/USD | 0.562 | 53.85 | +0.12% | 41.03x | STRONG 72/100 | HIGH 60/100 | Watch |
| 9 | XRP/USD | 0.81529 | 52.47 | +0.12% | 0.31x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 10 | XBT/USD | 49513.3 | 52.00 | +0.28% | 0.09x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 11 | NEAR/USD | 2.2628 | 50.97 | -0.04% | 0.30x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | LINK/USD | 7.95103 | 49.54 | +0.02% | 0.34x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03748 | 85.37 | +1.19% | 1.13x | 19180 | STRONG 88/100 | HIGH 62/100 | Watch |
| 2 | SOL/USD ⭐ | 61.53 | 57.61 | +0.21% | 1.39x | 33438 | STRONG 84/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NIGHT/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
