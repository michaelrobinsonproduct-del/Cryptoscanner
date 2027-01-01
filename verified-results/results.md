# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T01:10:56.142498+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53066519818
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 37f1eacf75a60c5f22560350939a4267d0e14fe8 (atomic ledger/results publication)
**Ledger generation:** 6103 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 396.67 | 56.223 | 45.962 | +0.27% | -0.09% | 2.07x | 5.8 | 2027-01-01T01:10:47.766170+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.728e-06 | 56.108 | 40.974 | +0.35% | +0.03% | 2.92x | 5.4 | 2027-01-01T01:10:47.766170+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 3 | STRK/USD | 0.07745 | 50.763 | 53.295 | +0.40% | +0.43% | 0.53x | 9.0 | 2027-01-01T01:10:47.766170+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.4037 | 42.816 | 34.752 | +0.26% | -0.64% | 2.13x | 5.7 | 2027-01-01T01:10:47.766170+00:00 | Not calibrated | MODERATE 51/100 | HIGH 66/100 | Watch | WATCH |
| 5 | UNI/USD | 4.8062 | 42.696 | 46.144 | +0.32% | +0.45% | 0.43x | 3.5 | 2027-01-01T01:10:47.766170+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | AVNT/USD | 0.04326 | 40.412 | 37.974 | +2.32% | -0.25% | 1.37x | 18.5 | 2027-01-01T01:10:47.766170+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | SHIB/USD | 2.984e-06 | 34.660 | 37.532 | +0.88% | +0.34% | 0.54x | 6.7 | 2027-01-01T01:10:47.766170+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | SEI/USD | 0.0299 | 30.146 | 34.974 | +1.18% | +0.40% | 0.32x | 10.0 | 2027-01-01T01:10:47.766170+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | TON/USD | 0.693 | 28.334 | 29.265 | +0.29% | +0.14% | 0.83x | 14.5 | 2027-01-01T01:10:47.766170+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 53.295 | 0.07745 | +0.43% | 0.53x |
| 2 | UNI/USD | 46.144 | 4.8062 | +0.45% | 0.43x |
| 3 | XMR/USD | 45.962 | 396.67 | -0.09% | 2.07x |
| 4 | PEPE/USD | 40.974 | 3.728e-06 | +0.03% | 2.92x |
| 5 | AVNT/USD | 37.974 | 0.04326 | -0.25% | 1.37x |
| 6 | SHIB/USD | 37.532 | 2.984e-06 | +0.34% | 0.54x |
| 7 | SEI/USD | 34.974 | 0.0299 | +0.40% | 0.32x |
| 8 | PEARL/USD | 34.752 | 1.4037 | -0.64% | 2.13x |
| 9 | TON/USD | 29.265 | 0.693 | +0.14% | 0.83x |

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

- Persisted scans: 6103; predictions: 59167; observations: 3685864.
- Matured sampled outcomes across 1/6/24/48h: 183072; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1344 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53066519818 · **Generation:** 6103 · **Legacy run:** 53066519818
**Main quote time:** 2027-01-01T01:10:56.142498+00:00 · **Legacy report time:** 2027-01-01T01:11:30.015149+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 396.67 | 56.22 | -0.09% | 2.07x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 2 | PEPE/USD | 3.728e-06 | 56.11 | +0.03% | 2.92x | STRONG 73/100 | HIGH 55/100 | Watch |
| 3 | STRK/USD | 0.07745 | 50.76 | +0.43% | 0.53x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 4 | PEARL/USD | 1.4037 | 42.82 | -0.64% | 2.13x | MODERATE 51/100 | HIGH 66/100 | Watch |
| 5 | UNI/USD | 4.8062 | 42.70 | +0.45% | 0.43x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 6 | AVNT/USD | 0.04326 | 40.41 | -0.25% | 1.37x | WEAK 35/100 | VERY_HIGH 79/100 | Watch |
| 7 | SHIB/USD | 2.984e-06 | 34.66 | +0.34% | 0.54x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |
| 8 | SEI/USD | 0.0299 | 30.15 | +0.40% | 0.32x | WEAK 40/100 | VERY_HIGH 81/100 | Watch |
| 9 | TON/USD | 0.693 | 28.33 | +0.14% | 0.83x | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD | 0.5497 | 57.84 | +0.05% | 5.23x | 7238 | STRONG 74/100 | HIGH 55/100 | Watch |
| 2 | NEAR/USD | 2.5 | 52.75 | +0.38% | 2.38x | 21675 | STRONG 81/100 | HIGH 55/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
