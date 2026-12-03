# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T00:08:53.730278+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47000206074
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 9c034cf0fc8a0b24c67a27dda64efadc7054c829 (atomic ledger/results publication)
**Ledger generation:** 2792 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 59048.8 | 71.993 | 57.166 | +0.31% | +0.18% | 2.39x | 0.0 | 2026-12-03T00:08:48.497636+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 2.9346 | 38.588 | 27.402 | +0.58% | +1.46% | 1.39x | 34.6 | 2026-12-03T00:08:48.497636+00:00 | Not calibrated | MODERATE 54/100 | HIGH 67/100 | Watch | WATCH |
| 3 | UNI/USD | 4.7493 | 36.872 | 36.979 | +0.35% | +0.36% | 0.81x | 4.2 | 2026-12-03T00:08:48.497636+00:00 | Not calibrated | MODERATE 48/100 | HIGH 67/100 | Watch | WATCH |
| 4 | INJ/USD | 6.044 | 30.192 | 35.033 | +0.33% | +0.26% | 0.38x | 6.6 | 2026-12-03T00:08:48.497636+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 5 | USELESS/USD | 0.09715 | 24.816 | 27.333 | +0.29% | +0.70% | 0.40x | 24.8 | 2026-12-03T00:08:48.497636+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | LUNA/USD | 4.346e-05 | 20.937 | 20.222 | +0.70% | +1.28% | 0.43x | 34.7 | 2026-12-03T00:08:48.497636+00:00 | Not calibrated | WEAK 30/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 57.166 | 59048.8 | +0.18% | 2.39x |
| 2 | UNI/USD | 36.979 | 4.7493 | +0.36% | 0.81x |
| 3 | INJ/USD | 35.033 | 6.044 | +0.26% | 0.38x |
| 4 | PIEVERSE/USD | 27.402 | 2.9346 | +1.46% | 1.39x |
| 5 | USELESS/USD | 27.333 | 0.09715 | +0.70% | 0.40x |
| 6 | LUNA/USD | 20.222 | 4.346e-05 | +1.28% | 0.43x |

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

- Persisted scans: 2792; predictions: 25552; observations: 1693209.
- Matured sampled outcomes across 1/6/24/48h: 71020; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 356 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47000206074 · **Generation:** 2792 · **Legacy run:** 47000206074
**Main quote time:** 2026-12-03T00:08:53.730278+00:00 · **Legacy report time:** 2026-12-03T00:10:10.148524+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 59048.8 | 71.99 | +0.18% | 2.39x | STRONG 91/100 | HIGH 55/100 | Watch |
| 2 | PIEVERSE/USD ⭐ | 2.9346 | 38.59 | +1.46% | 1.39x | MODERATE 64/100 | HIGH 67/100 | Watch |
| 3 | UNI/USD ⭐ | 4.7493 | 36.87 | +0.36% | 0.81x | MODERATE 58/100 | HIGH 67/100 | Watch |
| 4 | INJ/USD | 6.044 | 30.19 | +0.26% | 0.38x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |
| 5 | USELESS/USD | 0.09715 | 24.82 | +0.70% | 0.40x | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | LUNA/USD | 4.346e-05 | 20.94 | +1.28% | 0.43x | WEAK 30/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 58981.1 | 60.36 | +0.17% | 2.38x | 126932 | STRONG 85/100 | HIGH 55/100 | Watch |
| 2 | PIEVERSE/USD ⭐ | 2.9346 | 38.51 | +0.72% | 1.26x | 4927 | MODERATE 59/100 | HIGH 61/100 | Watch |
| 3 | UNI/USD ⭐ | 4.7399 | 35.05 | +0.18% | 1.04x | 3988 | MODERATE 53/100 | HIGH 67/100 | Watch |

**Same-run overlap:** XBT/USD, PIEVERSE/USD, UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
