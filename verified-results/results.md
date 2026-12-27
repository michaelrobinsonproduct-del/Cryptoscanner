# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T07:22:02.025711+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52073711675
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9d7807671baac82ef4f670ab87fd9438cda7d0b3 (atomic ledger/results publication)
**Ledger generation:** 5550 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 49448 | 72.629 | 57.118 | +0.30% | +0.10% | 2.93x | 0.0 | 2026-12-27T07:21:55.301808+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ETH/USD | 1584.55 | 72.568 | 57.821 | +0.41% | -0.05% | 3.59x | 0.1 | 2026-12-27T07:21:55.301808+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SOL/USD | 60.1 | 70.689 | 56.271 | +0.30% | -0.12% | 4.28x | 1.7 | 2026-12-27T07:21:55.301808+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.1085 | 66.610 | 52.530 | +2.20% | -0.18% | 3.02x | 7.4 | 2026-12-27T07:21:55.301808+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5722 | 60.535 | 45.535 | +0.35% | +0.00% | 5.03x | 1.7 | 2026-12-27T07:21:55.301808+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 6 | STRK/USD | 0.06491 | 55.907 | 75.030 | +6.39% | -2.51% | 0.34x | 15.4 | 2026-12-27T07:21:55.301808+00:00 | Not calibrated | WEAK 28/100 | EXTREME 86/100 | Do nothing | WATCH |
| 7 | ZEC/USD | 809.33 | 54.107 | 59.091 | +0.71% | -0.27% | 0.63x | 1.7 | 2026-12-27T07:21:55.301808+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | NIGHT/USD | 0.03903 | 51.899 | 49.418 | +1.80% | -0.71% | 1.60x | 5.1 | 2026-12-27T07:21:55.301808+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XMR/USD | 391.1 | 51.837 | 53.332 | +0.51% | +0.49% | 0.61x | 10.5 | 2026-12-27T07:21:55.301808+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | UNI/USD | 4.566 | 51.353 | 40.063 | +0.48% | -0.58% | 2.42x | 6.1 | 2026-12-27T07:21:55.301808+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 11 | DGAI/USD | 0.69526 | 42.038 | 43.221 | +0.90% | -0.70% | 1.23x | 12.4 | 2026-12-27T07:21:55.301808+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 12 | DOT/USD | 0.5423 | 35.968 | 33.555 | +0.26% | -0.04% | 1.26x | 3.7 | 2026-12-27T07:21:55.301808+00:00 | Not calibrated | WEAK 28/100 | HIGH 66/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 75.030 | 0.06491 | -2.51% | 0.34x |
| 2 | ZEC/USD | 59.091 | 809.33 | -0.27% | 0.63x |
| 3 | ETH/USD | 57.821 | 1584.55 | -0.05% | 3.59x |
| 4 | XBT/USD | 57.118 | 49448 | +0.10% | 2.93x |
| 5 | SOL/USD | 56.271 | 60.1 | -0.12% | 4.28x |
| 6 | XMR/USD | 53.332 | 391.1 | +0.49% | 0.61x |
| 7 | ALGO/USD | 52.530 | 0.1085 | -0.18% | 3.02x |
| 8 | NIGHT/USD | 49.418 | 0.03903 | -0.71% | 1.60x |
| 9 | SUI/USD | 45.535 | 0.5722 | +0.00% | 5.03x |
| 10 | DGAI/USD | 43.221 | 0.69526 | -0.70% | 1.23x |
| 11 | UNI/USD | 40.063 | 4.566 | -0.58% | 2.42x |
| 12 | DOT/USD | 33.555 | 0.5423 | -0.04% | 1.26x |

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

- Persisted scans: 5550; predictions: 53476; observations: 3351495.
- Matured sampled outcomes across 1/6/24/48h: 162186; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52073711675 · **Generation:** 5550 · **Legacy run:** 52073711675
**Main quote time:** 2026-12-27T07:22:02.025711+00:00 · **Legacy report time:** 2026-12-27T07:22:30.202207+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 49448 | 72.63 | +0.10% | 2.93x | STRONG 91/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD | 1584.55 | 72.57 | -0.05% | 3.59x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | SOL/USD | 60.1 | 70.69 | -0.12% | 4.28x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 4 | ALGO/USD | 0.1085 | 66.61 | -0.18% | 3.02x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 5 | SUI/USD | 0.5722 | 60.53 | +0.00% | 5.03x | STRONG 75/100 | HIGH 55/100 | Watch |
| 6 | STRK/USD | 0.06491 | 55.91 | -2.51% | 0.34x | WEAK 28/100 | EXTREME 86/100 | Do nothing |
| 7 | ZEC/USD | 809.33 | 54.11 | -0.27% | 0.63x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | NIGHT/USD | 0.03903 | 51.90 | -0.71% | 1.60x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 9 | XMR/USD | 391.1 | 51.84 | +0.49% | 0.61x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 10 | UNI/USD | 4.566 | 51.35 | -0.58% | 2.42x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 11 | DGAI/USD | 0.69526 | 42.04 | -0.70% | 1.23x | WEAK 26/100 | VERY_HIGH 74/100 | Do nothing |
| 12 | DOT/USD | 0.5423 | 35.97 | -0.04% | 1.26x | WEAK 28/100 | HIGH 66/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 49475.4 | 64.30 | +0.10% | 2.93x | 109948 | STRONG 87/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
