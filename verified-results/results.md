# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T01:10:32.251573+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48910334861
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bf5237d229ca5add46a6560083a148193512ee38 (atomic ledger/results publication)
**Ledger generation:** 3850 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 57.62 | 62.873 | 58.164 | +0.58% | +0.17% | 1.38x | 1.7 | 2026-12-12T01:10:26.368315+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ETH/USD | 1454.63 | 59.253 | 57.782 | +0.40% | +0.17% | 1.06x | 0.1 | 2026-12-12T01:10:26.368315+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 3 | XBT/USD | 47294.3 | 54.594 | 60.383 | +0.77% | +0.24% | 0.30x | 0.0 | 2026-12-12T01:10:26.368315+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0475035 | 54.375 | 51.700 | +0.47% | +0.30% | 1.12x | 0.0 | 2026-12-12T01:10:26.368315+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 5 | VVV/USD | 22.169 | 52.684 | 59.159 | +1.38% | +0.26% | 0.22x | 7.7 | 2026-12-12T01:10:26.368315+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ZEC/USD | 720.06 | 52.175 | 57.075 | +0.44% | +0.18% | 0.42x | 1.9 | 2026-12-12T01:10:26.368315+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.5755 | 49.017 | 55.650 | +0.37% | +0.04% | 0.32x | 3.9 | 2026-12-12T01:10:26.368315+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | CAP/USD | 0.128615 | 45.429 | 40.184 | +0.35% | +0.73% | 1.16x | 11.9 | 2026-12-12T01:10:26.368315+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.6622 | 45.140 | 48.127 | +2.16% | -0.29% | 0.85x | 8.4 | 2026-12-12T01:10:26.368315+00:00 | Not calibrated | WEAK 28/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | XMR/USD | 339.87 | 40.849 | 48.338 | +0.52% | -0.31% | 0.41x | 20.7 | 2026-12-12T01:10:26.368315+00:00 | Not calibrated | WEAK 15/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | BNB/USD | 448.2 | 37.215 | 39.693 | +0.60% | +0.27% | 0.62x | 1.8 | 2026-12-12T01:10:26.368315+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | UNI/USD | 3.7842 | 36.213 | 36.009 | +0.34% | +0.24% | 0.90x | 3.7 | 2026-12-12T01:10:26.368315+00:00 | Not calibrated | MODERATE 48/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 60.383 | 47294.3 | +0.24% | 0.30x |
| 2 | VVV/USD | 59.159 | 22.169 | +0.26% | 0.22x |
| 3 | SOL/USD | 58.164 | 57.62 | +0.17% | 1.38x |
| 4 | ETH/USD | 57.782 | 1454.63 | +0.17% | 1.06x |
| 5 | ZEC/USD | 57.075 | 720.06 | +0.18% | 0.42x |
| 6 | NEAR/USD | 55.650 | 2.5755 | +0.04% | 0.32x |
| 7 | XDG/USD | 51.700 | 0.0475035 | +0.30% | 1.12x |
| 8 | XMR/USD | 48.338 | 339.87 | -0.31% | 0.41x |
| 9 | PEARL/USD | 48.127 | 1.6622 | -0.29% | 0.85x |
| 10 | CAP/USD | 40.184 | 0.128615 | +0.73% | 1.16x |
| 11 | BNB/USD | 39.693 | 448.2 | +0.27% | 0.62x |
| 12 | UNI/USD | 36.009 | 3.7842 | +0.24% | 0.90x |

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

- Persisted scans: 3850; predictions: 36441; observations: 2330135.
- Matured sampled outcomes across 1/6/24/48h: 104980; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 763 (sampled only; not a success-rate estimate).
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

**Writer:** 48910334861 · **Generation:** 3850 · **Legacy run:** 48910334861
**Main quote time:** 2026-12-12T01:10:32.251573+00:00 · **Legacy report time:** 2026-12-12T01:11:11.609087+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 57.62 | 62.87 | +0.17% | 1.38x | STRONG 76/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD ⭐ | 1454.63 | 59.25 | +0.17% | 1.06x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 3 | XBT/USD | 47294.3 | 54.59 | +0.24% | 0.30x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 4 | XDG/USD ⭐ | 0.0475035 | 54.37 | +0.30% | 1.12x | STRONG 72/100 | HIGH 62/100 | Watch |
| 5 | VVV/USD | 22.169 | 52.68 | +0.26% | 0.22x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 6 | ZEC/USD | 720.06 | 52.17 | +0.18% | 0.42x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 7 | NEAR/USD | 2.5755 | 49.02 | +0.04% | 0.32x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 8 | CAP/USD | 0.128615 | 45.43 | +0.73% | 1.16x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 9 | PEARL/USD | 1.6622 | 45.14 | -0.29% | 0.85x | WEAK 28/100 | HIGH 68/100 | Do nothing |
| 10 | XMR/USD | 339.87 | 40.85 | -0.31% | 0.41x | WEAK 15/100 | EXTREME 88/100 | Do nothing |
| 11 | BNB/USD | 448.2 | 37.22 | +0.27% | 0.62x | MODERATE 49/100 | VERY_HIGH 75/100 | Watch |
| 12 | UNI/USD | 3.7842 | 36.21 | +0.24% | 0.90x | MODERATE 48/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 57.61 | 57.29 | +0.17% | 1.38x | 37430 | STRONG 74/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD ⭐ | 1454.3 | 57.17 | +0.17% | 1.06x | 38773 | MODERATE 64/100 | HIGH 62/100 | Watch |
| 3 | XDG/USD ⭐ | 0.0475035 | 54.53 | +0.30% | 1.12x | 5575 | STRONG 72/100 | HIGH 62/100 | Watch |
| 4 | TRX/USD | 0.268171 | 45.26 | +0.08% | 1.67x | 5399 | MODERATE 58/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SOL/USD, ETH/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
