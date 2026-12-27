# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T15:17:03.518333+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52127875369
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 21b5d2ca12371197e97c889ac37fa7b541597111 (atomic ledger/results publication)
**Ledger generation:** 5582 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03927 | 72.518 | 55.087 | +2.43% | +0.49% | 3.59x | 5.1 | 2026-12-27T15:16:57.236597+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1593.07 | 61.679 | 61.600 | +0.95% | +0.03% | 0.99x | 0.1 | 2026-12-27T15:16:57.236597+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 3 | XBT/USD | 49802.9 | 61.266 | 62.158 | +1.02% | -0.01% | 0.92x | 0.0 | 2026-12-27T15:16:57.236597+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XMR/USD | 390.83 | 56.745 | 57.199 | +0.44% | +0.45% | 0.73x | 1.8 | 2026-12-27T15:16:57.236597+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.70949 | 55.904 | 56.134 | +2.96% | -0.49% | 1.22x | 15.2 | 2026-12-27T15:16:57.236597+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 6 | SOL/USD | 60.45 | 55.815 | 60.364 | +0.88% | +0.18% | 0.45x | 1.7 | 2026-12-27T15:16:57.236597+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ZEC/USD | 809.13 | 55.803 | 58.174 | +0.68% | -0.01% | 0.77x | 3.2 | 2026-12-27T15:16:57.236597+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | ALGO/USD | 0.10646 | 53.807 | 47.643 | +0.28% | +0.47% | 1.38x | 10.4 | 2026-12-27T15:16:57.236597+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 9 | LTC/USD | 42.75 | 47.173 | 53.951 | +1.35% | +0.12% | 0.26x | 2.3 | 2026-12-27T15:16:57.236597+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TRX/USD | 0.287085 | 45.953 | 36.944 | +0.48% | +0.00% | 1.90x | 1.0 | 2026-12-27T15:16:57.236597+00:00 | Not calibrated | MODERATE 58/100 | HIGH 60/100 | Watch | WATCH |
| 11 | BNB/USD | 469.08 | 43.766 | 35.078 | +0.53% | -0.05% | 1.90x | 2.3 | 2026-12-27T15:16:57.236597+00:00 | Not calibrated | WEAK 42/100 | HIGH 66/100 | Watch | WATCH |
| 12 | CC/USD | 0.09095 | 42.217 | 37.659 | +0.74% | +0.31% | 1.30x | 3.3 | 2026-12-27T15:16:57.236597+00:00 | Not calibrated | MODERATE 66/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 62.158 | 49802.9 | -0.01% | 0.92x |
| 2 | ETH/USD | 61.600 | 1593.07 | +0.03% | 0.99x |
| 3 | SOL/USD | 60.364 | 60.45 | +0.18% | 0.45x |
| 4 | ZEC/USD | 58.174 | 809.13 | -0.01% | 0.77x |
| 5 | XMR/USD | 57.199 | 390.83 | +0.45% | 0.73x |
| 6 | DGAI/USD | 56.134 | 0.70949 | -0.49% | 1.22x |
| 7 | NIGHT/USD | 55.087 | 0.03927 | +0.49% | 3.59x |
| 8 | LTC/USD | 53.951 | 42.75 | +0.12% | 0.26x |
| 9 | ALGO/USD | 47.643 | 0.10646 | +0.47% | 1.38x |
| 10 | CC/USD | 37.659 | 0.09095 | +0.31% | 1.30x |
| 11 | TRX/USD | 36.944 | 0.287085 | +0.00% | 1.90x |
| 12 | BNB/USD | 35.078 | 469.08 | -0.05% | 1.90x |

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

- Persisted scans: 5582; predictions: 53856; observations: 3370823.
- Matured sampled outcomes across 1/6/24/48h: 163318; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52127875369 · **Generation:** 5582 · **Legacy run:** 52127875369
**Main quote time:** 2026-12-27T15:17:03.518333+00:00 · **Legacy report time:** 2026-12-27T15:17:34.710823+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03927 | 72.52 | +0.49% | 3.59x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD | 1593.07 | 61.68 | +0.03% | 0.99x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 3 | XBT/USD | 49802.9 | 61.27 | -0.01% | 0.92x | WEAK 36/100 | HIGH 68/100 | Watch |
| 4 | XMR/USD | 390.83 | 56.74 | +0.45% | 0.73x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 5 | DGAI/USD | 0.70949 | 55.90 | -0.49% | 1.22x | WEAK 33/100 | VERY_HIGH 74/100 | Do nothing |
| 6 | SOL/USD | 60.45 | 55.81 | +0.18% | 0.45x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 7 | ZEC/USD | 809.13 | 55.80 | -0.01% | 0.77x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 8 | ALGO/USD | 0.10646 | 53.81 | +0.47% | 1.38x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 9 | LTC/USD | 42.75 | 47.17 | +0.12% | 0.26x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 10 | TRX/USD | 0.287085 | 45.95 | +0.00% | 1.90x | MODERATE 58/100 | HIGH 60/100 | Watch |
| 11 | BNB/USD | 469.08 | 43.77 | -0.05% | 1.90x | WEAK 42/100 | HIGH 66/100 | Watch |
| 12 | CC/USD | 0.09095 | 42.22 | +0.31% | 1.30x | MODERATE 66/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03927 | 76.86 | +0.49% | 3.59x | 24169 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | BLESS/USD | 0.011405 | 70.44 | +3.20% | 1.20x | 1468 | MODERATE 60/100 | EXTREME 89/100 | Do nothing |

**Same-run overlap:** NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
