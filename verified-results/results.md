# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T21:10:11.657405+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46970353208
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 94858dd77c45c31c4f7436c1216ceba46b5c32c9 (atomic ledger/results publication)
**Ledger generation:** 2777 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FIGHT/USD | 0.02627 | 87.936 | 70.130 | +5.04% | +1.43% | 2.07x | 30.5 | 2026-12-02T21:10:02.841110+00:00 | Not calibrated | STRONG 89/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | MON/USD | 0.0091 | 84.127 | 72.403 | +5.57% | -0.66% | 3.51x | 22.0 | 2026-12-02T21:10:02.841110+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | PONS/USD | 0.1243 | 77.874 | 68.049 | +7.43% | -1.03% | 6.84x | 16.1 | 2026-12-02T21:10:02.841110+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 83/100 | Watch | WATCH |
| 4 | NEAR/USD | 3.322 | 76.927 | 89.904 | +5.52% | -2.42% | 0.91x | 7.5 | 2026-12-02T21:10:02.841110+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 5 | SPACE/USD | 0.006546 | 75.531 | 72.236 | +7.00% | +2.01% | 0.32x | 9.2 | 2026-12-02T21:10:02.841110+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | TAO/USD | 185.1857 | 63.541 | 59.797 | +1.96% | -0.46% | 1.60x | 8.7 | 2026-12-02T21:10:02.841110+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SUI/USD | 0.6721 | 63.382 | 55.672 | +0.72% | -0.56% | 2.05x | 1.5 | 2026-12-02T21:10:02.841110+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SENT/USD | 0.026755 | 62.298 | 59.676 | +4.33% | -0.33% | 1.43x | 4.5 | 2026-12-02T21:10:02.841110+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | TRX/USD | 0.291286 | 60.712 | 45.642 | +1.04% | +0.01% | 13.87x | 0.7 | 2026-12-02T21:10:02.841110+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 10 | USELESS/USD | 0.10166 | 56.177 | 66.578 | +9.94% | -0.56% | 0.24x | 32.5 | 2026-12-02T21:10:02.841110+00:00 | Not calibrated | WEAK 23/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | ETH/USD | 1668.36 | 52.239 | 57.797 | +0.40% | -0.34% | 0.61x | 0.1 | 2026-12-02T21:10:02.841110+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XAUT/USD | 3648.9 | 50.306 | 44.332 | +1.66% | -0.15% | 1.67x | 0.5 | 2026-12-02T21:10:02.841110+00:00 | Not calibrated | MODERATE 45/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 89.904 | 3.322 | -2.42% | 0.91x |
| 2 | MON/USD | 72.403 | 0.0091 | -0.66% | 3.51x |
| 3 | SPACE/USD | 72.236 | 0.006546 | +2.01% | 0.32x |
| 4 | FIGHT/USD | 70.130 | 0.02627 | +1.43% | 2.07x |
| 5 | PONS/USD | 68.049 | 0.1243 | -1.03% | 6.84x |
| 6 | USELESS/USD | 66.578 | 0.10166 | -0.56% | 0.24x |
| 7 | TAO/USD | 59.797 | 185.1857 | -0.46% | 1.60x |
| 8 | SENT/USD | 59.676 | 0.026755 | -0.33% | 1.43x |
| 9 | ETH/USD | 57.797 | 1668.36 | -0.34% | 0.61x |
| 10 | SUI/USD | 55.672 | 0.6721 | -0.56% | 2.05x |
| 11 | TRX/USD | 45.642 | 0.291286 | +0.01% | 13.87x |
| 12 | XAUT/USD | 44.332 | 3648.9 | -0.15% | 1.67x |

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

- Persisted scans: 2777; predictions: 25390; observations: 1684059.
- Matured sampled outcomes across 1/6/24/48h: 70215; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 346 (sampled only; not a success-rate estimate).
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

**Writer:** 46970353208 · **Generation:** 2777 · **Legacy run:** 46970353208
**Main quote time:** 2026-12-02T21:10:11.657405+00:00 · **Legacy report time:** 2026-12-02T21:11:16.406196+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD ⭐ | 0.02627 | 87.94 | +1.43% | 2.07x | STRONG 99/100 | HIGH 67/100 | Consider small entry |
| 2 | MON/USD | 0.0091 | 84.13 | -0.66% | 3.51x | MODERATE 62/100 | VERY_HIGH 73/100 | Watch |
| 3 | PONS/USD | 0.1243 | 77.87 | -1.03% | 6.84x | MODERATE 64/100 | VERY_HIGH 83/100 | Watch |
| 4 | NEAR/USD | 3.322 | 76.93 | -2.42% | 0.91x | WEAK 43/100 | VERY_HIGH 72/100 | Do nothing |
| 5 | SPACE/USD | 0.006546 | 75.53 | +2.01% | 0.32x | MODERATE 68/100 | VERY_HIGH 75/100 | Watch |
| 6 | TAO/USD | 185.1857 | 63.54 | -0.46% | 1.60x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 7 | SUI/USD | 0.6721 | 63.38 | -0.56% | 2.05x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 8 | SENT/USD | 0.026755 | 62.30 | -0.33% | 1.43x | MODERATE 51/100 | VERY_HIGH 73/100 | Watch |
| 9 | TRX/USD | 0.291286 | 60.71 | +0.01% | 13.87x | STRONG 75/100 | HIGH 55/100 | Watch |
| 10 | USELESS/USD | 0.10166 | 56.18 | -0.56% | 0.24x | WEAK 23/100 | EXTREME 88/100 | Do nothing |
| 11 | ETH/USD | 1668.36 | 52.24 | -0.34% | 0.61x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XAUT/USD | 3648.9 | 50.31 | -0.15% | 1.67x | MODERATE 45/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD ⭐ | 0.02639 | 90.65 | +1.43% | 2.07x | 12509 | STRONG 95/100 | VERY_HIGH 77/100 | Watch |

**Same-run overlap:** FIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
