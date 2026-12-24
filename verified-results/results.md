# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T02:56:33.121473+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51494879249
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** dfcf759a0adef061b392ae8de5d7e81059d9e177 (atomic ledger/results publication)
**Ledger generation:** 5226 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 602; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1532.21 | 70.085 | 58.126 | +0.50% | +0.12% | 2.13x | 0.8 | 2026-12-24T02:56:25.644410+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 2 | TAO/USD | 169.9328 | 53.831 | 57.663 | +0.69% | -0.18% | 0.70x | 4.3 | 2026-12-24T02:56:25.644410+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | UNI/USD | 4.3828 | 51.531 | 36.497 | +0.57% | +0.01% | 2.81x | 5.9 | 2026-12-24T02:56:25.644410+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 4 | CC/USD | 0.07958 | 44.733 | 36.833 | +0.73% | +0.84% | 1.37x | 7.5 | 2026-12-24T02:56:25.644410+00:00 | Not calibrated | MODERATE 67/100 | HIGH 60/100 | Watch | WATCH |
| 5 | LINK/USD | 7.77177 | 37.462 | 41.518 | +0.79% | +0.04% | 0.58x | 4.3 | 2026-12-24T02:56:25.644410+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ONDO/USD | 0.16307 | 35.775 | 41.247 | +0.92% | +0.39% | 0.26x | 7.4 | 2026-12-24T02:56:25.644410+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XDC/USD | 0.02519 | 34.990 | 23.835 | +0.36% | +0.08% | 2.08x | 19.9 | 2026-12-24T02:56:25.644410+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | USELESS/USD | 0.11713 | 32.578 | 30.178 | +0.90% | +0.34% | 1.07x | 23.1 | 2026-12-24T02:56:25.644410+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 79/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 58.126 | 1532.21 | +0.12% | 2.13x |
| 2 | TAO/USD | 57.663 | 169.9328 | -0.18% | 0.70x |
| 3 | LINK/USD | 41.518 | 7.77177 | +0.04% | 0.58x |
| 4 | ONDO/USD | 41.247 | 0.16307 | +0.39% | 0.26x |
| 5 | CC/USD | 36.833 | 0.07958 | +0.84% | 1.37x |
| 6 | UNI/USD | 36.497 | 4.3828 | +0.01% | 2.81x |
| 7 | USELESS/USD | 30.178 | 0.11713 | +0.34% | 1.07x |
| 8 | XDC/USD | 23.835 | 0.02519 | +0.08% | 2.08x |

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

- Persisted scans: 5226; predictions: 50467; observations: 3156098.
- Matured sampled outcomes across 1/6/24/48h: 148973; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1076 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51494879249 · **Generation:** 5226 · **Legacy run:** 51494879249
**Main quote time:** 2026-12-24T02:56:33.121473+00:00 · **Legacy report time:** 2026-12-24T02:57:33.681894+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1532.21 | 70.09 | +0.12% | 2.13x | STRONG 90/100 | HIGH 55/100 | Watch |
| 2 | TAO/USD | 169.9328 | 53.83 | -0.18% | 0.70x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | UNI/USD | 4.3828 | 51.53 | +0.01% | 2.81x | STRONG 71/100 | HIGH 60/100 | Watch |
| 4 | CC/USD | 0.07958 | 44.73 | +0.84% | 1.37x | MODERATE 67/100 | HIGH 60/100 | Watch |
| 5 | LINK/USD | 7.77177 | 37.46 | +0.04% | 0.58x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |
| 6 | ONDO/USD | 0.16307 | 35.77 | +0.39% | 0.26x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 7 | XDC/USD | 0.02519 | 34.99 | +0.08% | 2.08x | MODERATE 57/100 | VERY_HIGH 73/100 | Watch |
| 8 | USELESS/USD | 0.11713 | 32.58 | +0.34% | 1.07x | WEAK 41/100 | VERY_HIGH 79/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1531.82 | 62.50 | +0.12% | 2.13x | 42545 | STRONG 86/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
