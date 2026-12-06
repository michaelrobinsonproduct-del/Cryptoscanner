# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T12:06:16.207170+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47647207033
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** e7088e6419385534b632aec5644ce8e9119ce4cb (atomic ledger/results publication)
**Ledger generation:** 3241 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.78 | 103.763 | 89.733 | +5.19% | -0.19% | 6.16x | 3.2 | 2026-12-06T12:06:08.628308+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.275e-06 | 95.066 | 92.552 | +8.95% | -0.21% | 1.36x | 6.1 | 2026-12-06T12:06:08.628308+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | BCH/USD | 171.74 | 92.821 | 88.299 | +8.79% | -1.10% | 2.00x | 8.2 | 2026-12-06T12:06:08.628308+00:00 | Not calibrated | STRONG 76/100 | HIGH 65/100 | Watch | WATCH |
| 4 | SOL/USD | 60.08 | 91.442 | 97.864 | +6.24% | -0.12% | 0.42x | 1.7 | 2026-12-06T12:06:08.628308+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | ETH/USD | 1404.66 | 87.244 | 95.434 | +5.78% | -0.26% | 0.31x | 0.1 | 2026-12-06T12:06:08.628308+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | INJ/USD | 5.262 | 85.678 | 96.194 | +7.85% | -1.24% | 0.57x | 7.6 | 2026-12-06T12:06:08.628308+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 7 | AAVE/USD | 82.58 | 84.705 | 85.679 | +8.27% | +0.61% | 0.60x | 8.5 | 2026-12-06T12:06:08.628308+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | TAO/USD | 151.6766 | 83.966 | 89.061 | +5.24% | -0.33% | 0.66x | 5.2 | 2026-12-06T12:06:08.628308+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0468405 | 83.154 | 91.190 | +5.28% | -0.13% | 0.26x | 1.6 | 2026-12-06T12:06:08.628308+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | ARB/USD | 0.113 | 82.842 | 85.711 | +11.55% | +0.71% | 0.36x | 17.7 | 2026-12-06T12:06:08.628308+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5814 | 79.845 | 79.594 | +3.64% | +0.10% | 0.97x | 1.7 | 2026-12-06T12:06:08.628308+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XBT/USD | 44963.8 | 78.718 | 85.228 | +4.50% | -0.59% | 0.64x | 2.5 | 2026-12-06T12:06:08.628308+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SOL/USD | 97.864 | 60.08 | -0.12% | 0.42x |
| 2 | INJ/USD | 96.194 | 5.262 | -1.24% | 0.57x |
| 3 | ETH/USD | 95.434 | 1404.66 | -0.26% | 0.31x |
| 4 | PEPE/USD | 92.552 | 3.275e-06 | -0.21% | 1.36x |
| 5 | XDG/USD | 91.190 | 0.0468405 | -0.13% | 0.26x |
| 6 | HYPE/USD | 89.733 | 61.78 | -0.19% | 6.16x |
| 7 | TAO/USD | 89.061 | 151.6766 | -0.33% | 0.66x |
| 8 | BCH/USD | 88.299 | 171.74 | -1.10% | 2.00x |
| 9 | ARB/USD | 85.711 | 0.113 | +0.71% | 0.36x |
| 10 | AAVE/USD | 85.679 | 82.58 | +0.61% | 0.60x |
| 11 | XBT/USD | 85.228 | 44963.8 | -0.59% | 0.64x |
| 12 | SUI/USD | 79.594 | 0.5814 | +0.10% | 0.97x |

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

- Persisted scans: 3241; predictions: 29853; observations: 1965633.
- Matured sampled outcomes across 1/6/24/48h: 83731; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 523 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47647207033 · **Generation:** 3241 · **Legacy run:** 47647207033
**Main quote time:** 2026-12-06T12:06:16.207170+00:00 · **Legacy report time:** 2026-12-06T12:06:39.662516+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 61.78 | 103.76 | -0.19% | 6.16x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | PEPE/USD | 3.275e-06 | 95.07 | -0.21% | 1.36x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 3 | BCH/USD | 171.74 | 92.82 | -1.10% | 2.00x | STRONG 76/100 | HIGH 65/100 | Watch |
| 4 | SOL/USD | 60.08 | 91.44 | -0.12% | 0.42x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 5 | ETH/USD | 1404.66 | 87.24 | -0.26% | 0.31x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 6 | INJ/USD | 5.262 | 85.68 | -1.24% | 0.57x | MODERATE 48/100 | VERY_HIGH 80/100 | Do nothing |
| 7 | AAVE/USD | 82.58 | 84.71 | +0.61% | 0.60x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 8 | TAO/USD | 151.6766 | 83.97 | -0.33% | 0.66x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 9 | XDG/USD | 0.0468405 | 83.15 | -0.13% | 0.26x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 10 | ARB/USD | 0.113 | 82.84 | +0.71% | 0.36x | MODERATE 66/100 | VERY_HIGH 76/100 | Watch |
| 11 | SUI/USD | 0.5814 | 79.85 | +0.10% | 0.97x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 12 | XBT/USD | 44963.8 | 78.72 | -0.59% | 0.64x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.06969 | 96.95 | +9.09% | 1.99x | 31560 | STRONG 78/100 | EXTREME 87/100 | Do nothing |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
