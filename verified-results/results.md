# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T16:26:23.353785+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51813490764
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d1d1e13d3ebf14a7ba1b04903cfdd94f0d41f70d (atomic ledger/results publication)
**Ledger generation:** 5393 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.70892 | 82.589 | 74.771 | +7.70% | +0.63% | 1.46x | 27.8 | 2026-12-25T16:26:16.944230+00:00 | Not calibrated | STRONG 76/100 | HIGH 67/100 | Watch | WATCH |
| 2 | CAP/USD | 0.1037 | 70.150 | 58.746 | +8.19% | +2.10% | 1.09x | 45.0 | 2026-12-25T16:26:16.944230+00:00 | Not calibrated | MODERATE 55/100 | EXTREME 89/100 | Do nothing | WATCH |
| 3 | XMR/USD | 389.79 | 68.545 | 63.590 | +1.47% | +0.52% | 1.24x | 3.3 | 2026-12-25T16:26:16.944230+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 4 | CC/USD | 0.08525 | 65.207 | 60.874 | +3.33% | +0.62% | 1.13x | 2.3 | 2026-12-25T16:26:16.944230+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.03768 | 62.965 | 63.401 | +3.77% | +0.37% | 0.77x | 2.7 | 2026-12-25T16:26:16.944230+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ETH/USD | 1575.39 | 58.441 | 60.577 | +0.96% | +0.24% | 0.67x | 2.3 | 2026-12-25T16:26:16.944230+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XBT/USD | 49399.9 | 52.970 | 58.077 | +0.44% | +0.16% | 0.41x | 0.0 | 2026-12-25T16:26:16.944230+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ANTS/USD | 0.5065 | 44.709 | 45.078 | +1.97% | -1.35% | 1.64x | 7.9 | 2026-12-25T16:26:16.944230+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 9 | TAO/USD | 169.2346 | 41.972 | 42.762 | +0.37% | +0.51% | 0.67x | 7.2 | 2026-12-25T16:26:16.944230+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.925e-06 | 36.784 | 42.094 | +0.38% | +0.00% | 0.47x | 5.1 | 2026-12-25T16:26:16.944230+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | BNB/USD | 465.34 | 34.408 | 37.531 | +0.42% | +0.15% | 0.61x | 1.7 | 2026-12-25T16:26:16.944230+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | DOT/USD | 0.5609 | 28.142 | 37.163 | +0.34% | +0.09% | 0.05x | 3.6 | 2026-12-25T16:26:16.944230+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 74.771 | 0.70892 | +0.63% | 1.46x |
| 2 | XMR/USD | 63.590 | 389.79 | +0.52% | 1.24x |
| 3 | NIGHT/USD | 63.401 | 0.03768 | +0.37% | 0.77x |
| 4 | CC/USD | 60.874 | 0.08525 | +0.62% | 1.13x |
| 5 | ETH/USD | 60.577 | 1575.39 | +0.24% | 0.67x |
| 6 | CAP/USD | 58.746 | 0.1037 | +2.10% | 1.09x |
| 7 | XBT/USD | 58.077 | 49399.9 | +0.16% | 0.41x |
| 8 | ANTS/USD | 45.078 | 0.5065 | -1.35% | 1.64x |
| 9 | TAO/USD | 42.762 | 169.2346 | +0.51% | 0.67x |
| 10 | PEPE/USD | 42.094 | 3.925e-06 | +0.00% | 0.47x |
| 11 | BNB/USD | 37.531 | 465.34 | +0.15% | 0.61x |
| 12 | DOT/USD | 37.163 | 0.5609 | +0.09% | 0.05x |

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

- Persisted scans: 5393; predictions: 52403; observations: 3256789.
- Matured sampled outcomes across 1/6/24/48h: 156137; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51813490764 · **Generation:** 5393 · **Legacy run:** 51813490764
**Main quote time:** 2026-12-25T16:26:23.353785+00:00 · **Legacy report time:** 2026-12-25T16:26:53.239137+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.70892 | 82.59 | +0.63% | 1.46x | STRONG 86/100 | HIGH 67/100 | Watch |
| 2 | CAP/USD ⭐ | 0.1037 | 70.15 | +2.10% | 1.09x | MODERATE 65/100 | EXTREME 89/100 | Do nothing |
| 3 | XMR/USD ⭐ | 389.79 | 68.55 | +0.52% | 1.24x | STRONG 79/100 | HIGH 62/100 | Watch |
| 4 | CC/USD ⭐ | 0.08525 | 65.21 | +0.62% | 1.13x | STRONG 78/100 | HIGH 62/100 | Watch |
| 5 | NIGHT/USD | 0.03768 | 62.97 | +0.37% | 0.77x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 6 | ETH/USD | 1575.39 | 58.44 | +0.24% | 0.67x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 7 | XBT/USD | 49399.9 | 52.97 | +0.16% | 0.41x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 8 | ANTS/USD | 0.5065 | 44.71 | -1.35% | 1.64x | WEAK 42/100 | VERY_HIGH 70/100 | Do nothing |
| 9 | TAO/USD | 169.2346 | 41.97 | +0.51% | 0.67x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 10 | PEPE/USD | 3.925e-06 | 36.78 | +0.00% | 0.47x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |
| 11 | BNB/USD | 465.34 | 34.41 | +0.15% | 0.61x | WEAK 37/100 | VERY_HIGH 75/100 | Watch |
| 12 | DOT/USD | 0.5609 | 28.14 | +0.09% | 0.05x | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.103747 | 86.34 | +2.10% | 1.09x | 8467 | STRONG 88/100 | HIGH 67/100 | Watch |
| 2 | CC/USD ⭐ | 0.08538 | 84.15 | +0.62% | 1.13x | 8026 | STRONG 87/100 | HIGH 62/100 | Watch |
| 3 | DGAI/USD ⭐ | 0.70901 | 81.97 | +0.63% | 1.46x | 42548 | STRONG 91/100 | HIGH 61/100 | Watch |
| 4 | XMR/USD ⭐ | 389.71 | 70.30 | +0.52% | 1.24x | 10828 | STRONG 80/100 | HIGH 62/100 | Watch |

**Same-run overlap:** DGAI/USD, CAP/USD, XMR/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
