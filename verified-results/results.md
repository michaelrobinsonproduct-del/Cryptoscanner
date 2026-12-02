# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T06:32:48.808607+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46825042577
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** e214e350da954f16feb7fd0ed6680cc788b3deca (atomic ledger/results publication)
**Ledger generation:** 2694 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CT/USD | 0.1457 | 84.202 | 62.194 | +8.33% | +1.40% | 16.04x | 27.5 | 2026-12-02T06:32:42.013299+00:00 | Not calibrated | STRONG 87/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | XMR/USD | 399.83 | 79.725 | 73.274 | +3.00% | +0.70% | 1.29x | 5.5 | 2026-12-02T06:32:42.013299+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0592649 | 68.773 | 58.406 | +1.00% | -0.07% | 2.07x | 0.4 | 2026-12-02T06:32:42.013299+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XBT/USD | 59809.7 | 61.935 | 57.027 | +0.29% | +0.12% | 1.43x | 0.0 | 2026-12-02T06:32:42.013299+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ETH/USD | 1666.29 | 54.916 | 56.925 | +0.28% | +0.06% | 0.77x | 0.1 | 2026-12-02T06:32:42.013299+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 6 | BNB/USD | 567.19 | 52.847 | 37.503 | +0.29% | +0.07% | 2.51x | 2.8 | 2026-12-02T06:32:42.013299+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 7 | TRX/USD | 0.29032 | 50.864 | 46.922 | +0.71% | +0.03% | 1.38x | 1.2 | 2026-12-02T06:32:42.013299+00:00 | Not calibrated | MODERATE 60/100 | HIGH 55/100 | Watch | WATCH |
| 8 | QNT/USD | 146.42 | 46.617 | 47.403 | +2.11% | +0.39% | 0.73x | 7.5 | 2026-12-02T06:32:42.013299+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | PEAQ/USD | 0.02411 | 46.583 | 48.502 | +3.12% | -0.25% | 0.93x | 8.3 | 2026-12-02T06:32:42.013299+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 10 | SKY/USD | 0.05168 | 35.851 | 41.612 | +1.77% | -0.42% | 0.64x | 11.6 | 2026-12-02T06:32:42.013299+00:00 | Not calibrated | WEAK 18/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | XAUT/USD | 3602.1 | 34.167 | 36.573 | +0.36% | +0.17% | 0.68x | 0.6 | 2026-12-02T06:32:42.013299+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | WIF/USD | 0.1374 | 31.732 | 30.345 | +0.44% | +0.07% | 1.10x | 7.3 | 2026-12-02T06:32:42.013299+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 73.274 | 399.83 | +0.70% | 1.29x |
| 2 | CT/USD | 62.194 | 0.1457 | +1.40% | 16.04x |
| 3 | XDG/USD | 58.406 | 0.0592649 | -0.07% | 2.07x |
| 4 | XBT/USD | 57.027 | 59809.7 | +0.12% | 1.43x |
| 5 | ETH/USD | 56.925 | 1666.29 | +0.06% | 0.77x |
| 6 | PEAQ/USD | 48.502 | 0.02411 | -0.25% | 0.93x |
| 7 | QNT/USD | 47.403 | 146.42 | +0.39% | 0.73x |
| 8 | TRX/USD | 46.922 | 0.29032 | +0.03% | 1.38x |
| 9 | SKY/USD | 41.612 | 0.05168 | -0.42% | 0.64x |
| 10 | BNB/USD | 37.503 | 567.19 | +0.07% | 2.51x |
| 11 | XAUT/USD | 36.573 | 3602.1 | +0.17% | 0.68x |
| 12 | WIF/USD | 30.345 | 0.1374 | +0.07% | 1.10x |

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

- Persisted scans: 2694; predictions: 24430; observations: 1633370.
- Matured sampled outcomes across 1/6/24/48h: 66317; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 284 (sampled only; not a success-rate estimate).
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

**Writer:** 46825042577 · **Generation:** 2694 · **Legacy run:** 46825042577
**Main quote time:** 2026-12-02T06:32:48.808607+00:00 · **Legacy report time:** 2026-12-02T06:33:48.444893+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CT/USD ⭐ | 0.1457 | 84.20 | +1.40% | 16.04x | STRONG 97/100 | VERY_HIGH 79/100 | Watch |
| 2 | XMR/USD ⭐ | 399.83 | 79.73 | +0.70% | 1.29x | STRONG 85/100 | HIGH 55/100 | Watch |
| 3 | XDG/USD | 0.0592649 | 68.77 | -0.07% | 2.07x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 4 | XBT/USD ⭐ | 59809.7 | 61.94 | +0.12% | 1.43x | STRONG 76/100 | HIGH 55/100 | Watch |
| 5 | ETH/USD | 1666.29 | 54.92 | +0.06% | 0.77x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 6 | BNB/USD ⭐ | 567.19 | 52.85 | +0.07% | 2.51x | STRONG 81/100 | HIGH 55/100 | Watch |
| 7 | TRX/USD | 0.29032 | 50.86 | +0.03% | 1.38x | MODERATE 60/100 | HIGH 55/100 | Watch |
| 8 | QNT/USD | 146.42 | 46.62 | +0.39% | 0.73x | MODERATE 53/100 | VERY_HIGH 75/100 | Watch |
| 9 | PEAQ/USD | 0.02411 | 46.58 | -0.25% | 0.93x | WEAK 28/100 | VERY_HIGH 80/100 | Do nothing |
| 10 | SKY/USD | 0.05168 | 35.85 | -0.42% | 0.64x | WEAK 18/100 | EXTREME 87/100 | Do nothing |
| 11 | XAUT/USD | 3602.1 | 34.17 | +0.17% | 0.68x | WEAK 37/100 | VERY_HIGH 75/100 | Watch |
| 12 | WIF/USD | 0.1374 | 31.73 | +0.07% | 1.10x | WEAK 41/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 399.71 | 87.46 | +0.70% | 1.29x | 11486 | STRONG 89/100 | HIGH 55/100 | Watch |
| 2 | CT/USD ⭐ | 0.1456 | 71.49 | +1.40% | 16.04x | 1285 | STRONG 91/100 | VERY_HIGH 79/100 | Watch |
| 3 | XBT/USD ⭐ | 59809.7 | 57.54 | +0.12% | 1.43x | 150903 | STRONG 74/100 | HIGH 55/100 | Watch |
| 4 | BNB/USD ⭐ | 567.13 | 46.82 | +0.07% | 2.51x | 3679 | STRONG 78/100 | HIGH 55/100 | Watch |

**Same-run overlap:** CT/USD, XMR/USD, XBT/USD, BNB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
