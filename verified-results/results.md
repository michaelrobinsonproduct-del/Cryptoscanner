# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T19:46:09.528572+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49154597169
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** aafb1deb1a360b18c14585abbaa645b6816fa4c3 (atomic ledger/results publication)
**Ledger generation:** 4035 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 40.58 | 81.008 | 66.507 | +1.86% | +0.50% | 2.20x | 2.5 | 2026-12-13T19:46:03.264370+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.5166 | 80.040 | 64.702 | +1.75% | +0.07% | 25.92x | 5.2 | 2026-12-13T19:46:03.264370+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ETH/USD | 1477.61 | 73.730 | 64.620 | +1.38% | +0.18% | 1.82x | 0.1 | 2026-12-13T19:46:03.264370+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 4 | HYPE/USD | 61.38 | 71.638 | 78.861 | +3.52% | +0.28% | 0.14x | 1.6 | 2026-12-13T19:46:03.264370+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XRP/USD | 0.79007 | 67.734 | 65.914 | +1.66% | +0.12% | 1.12x | 1.4 | 2026-12-13T19:46:03.264370+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 6 | SOL/USD | 57.9 | 64.185 | 64.068 | +1.42% | +0.21% | 0.91x | 1.7 | 2026-12-13T19:46:03.264370+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ZEC/USD | 728.88 | 63.087 | 68.225 | +2.09% | +0.25% | 0.36x | 2.7 | 2026-12-13T19:46:03.264370+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XBT/USD | 47948.6 | 56.303 | 60.076 | +0.73% | +0.03% | 0.61x | 0.0 | 2026-12-13T19:46:03.264370+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XLM/USD | 0.124027 | 56.129 | 48.636 | +0.91% | -0.00% | 1.75x | 1.2 | 2026-12-13T19:46:03.264370+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XDG/USD | 0.048062 | 47.518 | 45.887 | +1.06% | +0.03% | 1.15x | 0.2 | 2026-12-13T19:46:03.264370+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 11 | TRX/USD | 0.276417 | 44.063 | 44.076 | +1.35% | -0.01% | 1.00x | 0.9 | 2026-12-13T19:46:03.264370+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 12 | DCR/USD | 9.533 | 36.483 | 34.306 | +0.64% | -0.08% | 1.26x | 2.1 | 2026-12-13T19:46:03.264370+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 78.861 | 61.38 | +0.28% | 0.14x |
| 2 | ZEC/USD | 68.225 | 728.88 | +0.25% | 0.36x |
| 3 | LTC/USD | 66.507 | 40.58 | +0.50% | 2.20x |
| 4 | XRP/USD | 65.914 | 0.79007 | +0.12% | 1.12x |
| 5 | NEAR/USD | 64.702 | 2.5166 | +0.07% | 25.92x |
| 6 | ETH/USD | 64.620 | 1477.61 | +0.18% | 1.82x |
| 7 | SOL/USD | 64.068 | 57.9 | +0.21% | 0.91x |
| 8 | XBT/USD | 60.076 | 47948.6 | +0.03% | 0.61x |
| 9 | XLM/USD | 48.636 | 0.124027 | -0.00% | 1.75x |
| 10 | XDG/USD | 45.887 | 0.048062 | +0.03% | 1.15x |
| 11 | TRX/USD | 44.076 | 0.276417 | -0.01% | 1.00x |
| 12 | DCR/USD | 34.306 | 9.533 | -0.08% | 1.26x |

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

- Persisted scans: 4035; predictions: 38648; observations: 2441426.
- Matured sampled outcomes across 1/6/24/48h: 113803; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 969 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49154597169 · **Generation:** 4035 · **Legacy run:** 49154597169
**Main quote time:** 2026-12-13T19:46:09.528572+00:00 · **Legacy report time:** 2026-12-13T19:47:05.140537+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 40.58 | 81.01 | +0.50% | 2.20x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.5166 | 80.04 | +0.07% | 25.92x | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | ETH/USD ⭐ | 1477.61 | 73.73 | +0.18% | 1.82x | STRONG 82/100 | HIGH 55/100 | Watch |
| 4 | HYPE/USD | 61.38 | 71.64 | +0.28% | 0.14x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 5 | XRP/USD ⭐ | 0.79007 | 67.73 | +0.12% | 1.12x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 6 | SOL/USD | 57.9 | 64.19 | +0.21% | 0.91x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 7 | ZEC/USD | 728.88 | 63.09 | +0.25% | 0.36x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 8 | XBT/USD | 47948.6 | 56.30 | +0.03% | 0.61x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 9 | XLM/USD | 0.124027 | 56.13 | -0.00% | 1.75x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 10 | XDG/USD | 0.048062 | 47.52 | +0.03% | 1.15x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 11 | TRX/USD | 0.276417 | 44.06 | -0.01% | 1.00x | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing |
| 12 | DCR/USD | 9.533 | 36.48 | -0.08% | 1.26x | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD | 0.85865 | 80.86 | +0.56% | 1.24x | 35539 | STRONG 70/100 | HIGH 68/100 | Watch |
| 2 | LTC/USD ⭐ | 40.62 | 76.72 | +0.50% | 2.20x | 13434 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | STRK/USD | 0.03876 | 73.55 | +1.22% | 1.14x | 3037 | MODERATE 67/100 | VERY_HIGH 73/100 | Watch |
| 4 | NEAR/USD ⭐ | 2.5138 | 73.54 | +0.07% | 25.92x | 9229 | STRONG 92/100 | HIGH 55/100 | Watch |
| 5 | ETH/USD ⭐ | 1475.68 | 70.65 | +0.18% | 1.82x | 29077 | STRONG 80/100 | HIGH 55/100 | Watch |
| 6 | XRP/USD ⭐ | 0.7884 | 69.92 | +0.12% | 1.12x | 14464 | STRONG 70/100 | HIGH 62/100 | Watch |

**Same-run overlap:** LTC/USD, NEAR/USD, ETH/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
