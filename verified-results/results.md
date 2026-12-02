# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T20:48:52.305388+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46966700569
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** f78634bbee52f2436a98ad388213a66909e6716e (atomic ledger/results publication)
**Ledger generation:** 2775 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 10s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.3783 | 119.741 | 96.453 | +7.31% | +1.66% | 10.10x | 7.1 | 2026-12-02T20:48:42.086538+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | MON/USD | 0.00926 | 85.547 | 78.779 | +7.42% | +1.77% | 0.79x | 21.7 | 2026-12-02T20:48:42.086538+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | TAO/USD | 185.7256 | 79.396 | 63.512 | +2.25% | +0.18% | 2.98x | 5.8 | 2026-12-02T20:48:42.086538+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SENT/USD | 0.026983 | 76.966 | 67.769 | +5.22% | +1.06% | 1.39x | 0.7 | 2026-12-02T20:48:42.086538+00:00 | Not calibrated | STRONG 83/100 | HIGH 67/100 | Watch | WATCH |
| 5 | ETH/USD | 1674.5 | 74.476 | 60.383 | +0.77% | -0.08% | 2.45x | 0.1 | 2026-12-02T20:48:42.086538+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SUI/USD | 0.6751 | 73.350 | 58.424 | +1.17% | -0.01% | 7.86x | 1.5 | 2026-12-02T20:48:42.086538+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SPACE/USD | 0.006424 | 71.431 | 64.440 | +5.00% | -1.60% | 2.79x | 4.7 | 2026-12-02T20:48:42.086538+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 8 | INJ/USD | 6.206 | 65.557 | 49.827 | +2.19% | +0.15% | 9.29x | 3.2 | 2026-12-02T20:48:42.086538+00:00 | Not calibrated | STRONG 78/100 | HIGH 60/100 | Watch | WATCH |
| 9 | XAUT/USD | 3655.7 | 61.219 | 45.795 | +1.85% | +0.08% | 2.55x | 0.3 | 2026-12-02T20:48:42.086538+00:00 | Not calibrated | STRONG 76/100 | HIGH 60/100 | Watch | WATCH |
| 10 | TRX/USD | 0.291263 | 60.336 | 45.501 | +1.04% | -0.03% | 13.46x | 1.1 | 2026-12-02T20:48:42.086538+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 11 | PNUT/USD | 0.02931 | 60.290 | 64.191 | +5.97% | -0.74% | 0.98x | 17.1 | 2026-12-02T20:48:42.086538+00:00 | Not calibrated | WEAK 30/100 | EXTREME 86/100 | Do nothing | WATCH |
| 12 | TIA/USD | 0.3354 | 50.296 | 38.408 | +1.30% | -0.62% | 18.87x | 3.0 | 2026-12-02T20:48:42.086538+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 96.453 | 3.3783 | +1.66% | 10.10x |
| 2 | MON/USD | 78.779 | 0.00926 | +1.77% | 0.79x |
| 3 | SENT/USD | 67.769 | 0.026983 | +1.06% | 1.39x |
| 4 | SPACE/USD | 64.440 | 0.006424 | -1.60% | 2.79x |
| 5 | PNUT/USD | 64.191 | 0.02931 | -0.74% | 0.98x |
| 6 | TAO/USD | 63.512 | 185.7256 | +0.18% | 2.98x |
| 7 | ETH/USD | 60.383 | 1674.5 | -0.08% | 2.45x |
| 8 | SUI/USD | 58.424 | 0.6751 | -0.01% | 7.86x |
| 9 | INJ/USD | 49.827 | 6.206 | +0.15% | 9.29x |
| 10 | XAUT/USD | 45.795 | 3655.7 | +0.08% | 2.55x |
| 11 | TRX/USD | 45.501 | 0.291263 | -0.03% | 13.46x |
| 12 | TIA/USD | 38.408 | 0.3354 | -0.62% | 18.87x |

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

- Persisted scans: 2775; predictions: 25366; observations: 1682839.
- Matured sampled outcomes across 1/6/24/48h: 70129; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 344 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46966700569 · **Generation:** 2775 · **Legacy run:** 46966700569
**Main quote time:** 2026-12-02T20:48:52.305388+00:00 · **Legacy report time:** 2026-12-02T20:50:03.235788+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.3783 | 119.74 | +1.66% | 10.10x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | MON/USD | 0.00926 | 85.55 | +1.77% | 0.79x | MODERATE 63/100 | VERY_HIGH 74/100 | Watch |
| 3 | TAO/USD ⭐ | 185.7256 | 79.40 | +0.18% | 2.98x | STRONG 95/100 | HIGH 55/100 | Watch |
| 4 | SENT/USD ⭐ | 0.026983 | 76.97 | +1.06% | 1.39x | STRONG 93/100 | HIGH 67/100 | Watch |
| 5 | ETH/USD ⭐ | 1674.5 | 74.48 | -0.08% | 2.45x | STRONG 77/100 | HIGH 61/100 | Watch |
| 6 | SUI/USD ⭐ | 0.6751 | 73.35 | -0.01% | 7.86x | STRONG 77/100 | HIGH 61/100 | Watch |
| 7 | SPACE/USD | 0.006424 | 71.43 | -1.60% | 2.79x | MODERATE 66/100 | VERY_HIGH 70/100 | Do nothing |
| 8 | INJ/USD | 6.206 | 65.56 | +0.15% | 9.29x | STRONG 78/100 | HIGH 60/100 | Watch |
| 9 | XAUT/USD | 3655.7 | 61.22 | +0.08% | 2.55x | STRONG 76/100 | HIGH 60/100 | Watch |
| 10 | TRX/USD | 0.291263 | 60.34 | -0.03% | 13.46x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 11 | PNUT/USD | 0.02931 | 60.29 | -0.74% | 0.98x | WEAK 30/100 | EXTREME 86/100 | Do nothing |
| 12 | TIA/USD | 0.3354 | 50.30 | -0.62% | 18.87x | MODERATE 55/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.3991 | 97.97 | +1.66% | 10.10x | 15233 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | FIGHT/USD | 0.02596 | 90.03 | +1.09% | 2.80x | 12671 | STRONG 85/100 | VERY_HIGH 77/100 | Watch |
| 3 | SENT/USD ⭐ | 0.027007 | 81.82 | +1.06% | 1.39x | 6806 | STRONG 96/100 | HIGH 67/100 | Watch |
| 4 | TAO/USD ⭐ | 186.0861 | 75.71 | +0.52% | 2.60x | 5293 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SUI/USD ⭐ | 0.6759 | 67.78 | +0.21% | 7.57x | 4373 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 6 | ETH/USD ⭐ | 1674.56 | 65.23 | +0.06% | 1.96x | 39549 | STRONG 78/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NEAR/USD, TAO/USD, SENT/USD, ETH/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
