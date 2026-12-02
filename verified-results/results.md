# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T21:19:33.757688+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46972186963
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 045626796d0dd6baffbe8dc218e4fa71f331a2d1 (atomic ledger/results publication)
**Ledger generation:** 2778 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00913 | 91.553 | 74.899 | +5.92% | +0.33% | 2.87x | 22.0 | 2026-12-02T21:19:25.370205+00:00 | Not calibrated | STRONG 91/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | PONS/USD | 0.1234 | 90.277 | 72.036 | +6.66% | +0.65% | 3.18x | 8.1 | 2026-12-02T21:19:25.370205+00:00 | Not calibrated | STRONG 100/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | NEAR/USD | 3.2957 | 81.098 | 85.241 | +4.69% | -0.41% | 0.79x | 5.2 | 2026-12-02T21:19:25.370205+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 4 | USELESS/USD | 0.1022 | 74.962 | 81.342 | +10.52% | +0.27% | 0.23x | 2.9 | 2026-12-02T21:19:25.370205+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SUI/USD | 0.6711 | 64.184 | 54.531 | +0.57% | -0.12% | 2.02x | 1.5 | 2026-12-02T21:19:25.370205+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 6 | RIVER/USD | 0.8294 | 61.425 | 55.993 | +4.99% | -0.41% | 1.75x | 22.9 | 2026-12-02T21:19:25.370205+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 7 | TAO/USD | 184.9955 | 59.120 | 60.874 | +1.85% | +0.08% | 0.79x | 4.7 | 2026-12-02T21:19:25.370205+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SPACE/USD | 0.006437 | 58.099 | 63.620 | +5.21% | +0.26% | 0.32x | 9.3 | 2026-12-02T21:19:25.370205+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | SENT/USD | 0.026702 | 55.217 | 53.910 | +4.12% | -0.38% | 1.32x | 13.1 | 2026-12-02T21:19:25.370205+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 10 | PENGU/USD | 0.004464 | 51.712 | 37.495 | +0.93% | -0.16% | 13.28x | 2.2 | 2026-12-02T21:19:25.370205+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 11 | SPX/USD | 0.278 | 46.546 | 32.981 | +0.54% | -0.29% | 13.63x | 3.6 | 2026-12-02T21:19:25.370205+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | XAUT/USD | 3647.4 | 42.870 | 44.181 | +1.62% | -0.09% | 0.91x | 0.3 | 2026-12-02T21:19:25.370205+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 85.241 | 3.2957 | -0.41% | 0.79x |
| 2 | USELESS/USD | 81.342 | 0.1022 | +0.27% | 0.23x |
| 3 | MON/USD | 74.899 | 0.00913 | +0.33% | 2.87x |
| 4 | PONS/USD | 72.036 | 0.1234 | +0.65% | 3.18x |
| 5 | SPACE/USD | 63.620 | 0.006437 | +0.26% | 0.32x |
| 6 | TAO/USD | 60.874 | 184.9955 | +0.08% | 0.79x |
| 7 | RIVER/USD | 55.993 | 0.8294 | -0.41% | 1.75x |
| 8 | SUI/USD | 54.531 | 0.6711 | -0.12% | 2.02x |
| 9 | SENT/USD | 53.910 | 0.026702 | -0.38% | 1.32x |
| 10 | XAUT/USD | 44.181 | 3647.4 | -0.09% | 0.91x |
| 11 | PENGU/USD | 37.495 | 0.004464 | -0.16% | 13.28x |
| 12 | SPX/USD | 32.981 | 0.278 | -0.29% | 13.63x |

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

- Persisted scans: 2778; predictions: 25402; observations: 1684669.
- Matured sampled outcomes across 1/6/24/48h: 70247; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 347 (sampled only; not a success-rate estimate).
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

**Writer:** 46972186963 · **Generation:** 2778 · **Legacy run:** 46972186963
**Main quote time:** 2026-12-02T21:19:33.757688+00:00 · **Legacy report time:** 2026-12-02T21:20:41.095525+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00913 | 91.55 | +0.33% | 2.87x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | PONS/USD | 0.1234 | 90.28 | +0.65% | 3.18x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 3 | NEAR/USD | 3.2957 | 81.10 | -0.41% | 0.79x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 4 | USELESS/USD | 0.1022 | 74.96 | +0.27% | 0.23x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 5 | SUI/USD | 0.6711 | 64.18 | -0.12% | 2.02x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 6 | RIVER/USD ⭐ | 0.8294 | 61.43 | -0.41% | 1.75x | MODERATE 51/100 | VERY_HIGH 78/100 | Watch |
| 7 | TAO/USD | 184.9955 | 59.12 | +0.08% | 0.79x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 8 | SPACE/USD | 0.006437 | 58.10 | +0.26% | 0.32x | MODERATE 59/100 | VERY_HIGH 75/100 | Watch |
| 9 | SENT/USD | 0.026702 | 55.22 | -0.38% | 1.32x | WEAK 43/100 | VERY_HIGH 79/100 | Watch |
| 10 | PENGU/USD | 0.004464 | 51.71 | -0.16% | 13.28x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 11 | SPX/USD | 0.278 | 46.55 | -0.29% | 13.63x | MODERATE 53/100 | VERY_HIGH 73/100 | Watch |
| 12 | XAUT/USD | 3647.4 | 42.87 | -0.09% | 0.91x | WEAK 26/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.0091 | 83.78 | +0.44% | 1.96x | 14298 | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 2 | RIVER/USD ⭐ | 0.8294 | 76.45 | +0.58% | 2.51x | 2298 | STRONG 93/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** MON/USD, RIVER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
