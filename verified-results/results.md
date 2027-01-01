# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T07:47:52.727420+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53108120949
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b0bb6df25381a9d6b6722d22f56170f386100455 (atomic ledger/results publication)
**Ledger generation:** 6130 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.04275 | 91.714 | 80.556 | +5.37% | +0.00% | 2.12x | 11.7 | 2027-01-01T07:47:44.116399+00:00 | Not calibrated | STRONG 86/100 | HIGH 61/100 | Watch | WATCH |
| 2 | MON/USD | 0.00935 | 82.875 | 72.825 | +7.97% | +0.64% | 1.68x | 21.4 | 2027-01-01T07:47:44.116399+00:00 | Not calibrated | STRONG 76/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | WLD/USD | 0.2374 | 78.339 | 71.226 | +5.23% | -1.58% | 12.50x | 4.2 | 2027-01-01T07:47:44.116399+00:00 | Not calibrated | MODERATE 69/100 | HIGH 65/100 | Do nothing | WATCH |
| 4 | DRIFT/USD | 0.006664 | 75.134 | 74.031 | +11.42% | -0.86% | 1.54x | 4.5 | 2027-01-01T07:47:44.116399+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | ZEC/USD | 1017.58 | 73.475 | 57.998 | +0.64% | +0.10% | 3.26x | 2.9 | 2027-01-01T07:47:44.116399+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SOL/USD | 60.08 | 67.311 | 58.270 | +0.59% | +0.02% | 1.90x | 1.7 | 2027-01-01T07:47:44.116399+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0463307 | 64.607 | 50.276 | +0.57% | -0.13% | 7.50x | 0.8 | 2027-01-01T07:47:44.116399+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.5557 | 63.783 | 69.608 | +2.34% | -0.39% | 0.61x | 3.5 | 2027-01-01T07:47:44.116399+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | TAO/USD | 153.8554 | 58.589 | 58.012 | +0.89% | +0.15% | 0.98x | 6.4 | 2027-01-01T07:47:44.116399+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 10 | VVV/USD | 35.363 | 57.823 | 62.719 | +1.80% | -0.05% | 0.54x | 8.2 | 2027-01-01T07:47:44.116399+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | SUI/USD | 0.5511 | 56.422 | 56.238 | +0.36% | -0.04% | 1.04x | 1.8 | 2027-01-01T07:47:44.116399+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XRP/USD | 0.7414 | 50.608 | 57.087 | +0.36% | +0.03% | 0.34x | 0.8 | 2027-01-01T07:47:44.116399+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 80.556 | 0.04275 | +0.00% | 2.12x |
| 2 | DRIFT/USD | 74.031 | 0.006664 | -0.86% | 1.54x |
| 3 | MON/USD | 72.825 | 0.00935 | +0.64% | 1.68x |
| 4 | WLD/USD | 71.226 | 0.2374 | -1.58% | 12.50x |
| 5 | NEAR/USD | 69.608 | 2.5557 | -0.39% | 0.61x |
| 6 | VVV/USD | 62.719 | 35.363 | -0.05% | 0.54x |
| 7 | SOL/USD | 58.270 | 60.08 | +0.02% | 1.90x |
| 8 | TAO/USD | 58.012 | 153.8554 | +0.15% | 0.98x |
| 9 | ZEC/USD | 57.998 | 1017.58 | +0.10% | 3.26x |
| 10 | XRP/USD | 57.087 | 0.7414 | +0.03% | 0.34x |
| 11 | SUI/USD | 56.238 | 0.5511 | -0.04% | 1.04x |
| 12 | XDG/USD | 50.276 | 0.0463307 | -0.13% | 7.50x |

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

- Persisted scans: 6130; predictions: 59451; observations: 3702222.
- Matured sampled outcomes across 1/6/24/48h: 184397; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1391 (sampled only; not a success-rate estimate).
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

**Writer:** 53108120949 · **Generation:** 6130 · **Legacy run:** 53108120949
**Main quote time:** 2027-01-01T07:47:52.727420+00:00 · **Legacy report time:** 2027-01-01T07:48:30.417535+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.04275 | 91.71 | +0.00% | 2.12x | STRONG 86/100 | HIGH 61/100 | Watch |
| 2 | MON/USD ⭐ | 0.00935 | 82.88 | +0.64% | 1.68x | STRONG 86/100 | HIGH 67/100 | Consider small entry |
| 3 | WLD/USD | 0.2374 | 78.34 | -1.58% | 12.50x | MODERATE 69/100 | HIGH 65/100 | Do nothing |
| 4 | DRIFT/USD | 0.006664 | 75.13 | -0.86% | 1.54x | MODERATE 58/100 | VERY_HIGH 73/100 | Watch |
| 5 | ZEC/USD ⭐ | 1017.58 | 73.47 | +0.10% | 3.26x | STRONG 92/100 | HIGH 55/100 | Watch |
| 6 | SOL/USD | 60.08 | 67.31 | +0.02% | 1.90x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 7 | XDG/USD | 0.0463307 | 64.61 | -0.13% | 7.50x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 8 | NEAR/USD | 2.5557 | 63.78 | -0.39% | 0.61x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 9 | TAO/USD | 153.8554 | 58.59 | +0.15% | 0.98x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 10 | VVV/USD | 35.363 | 57.82 | -0.05% | 0.54x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | SUI/USD | 0.5511 | 56.42 | -0.04% | 1.04x | WEAK 38/100 | HIGH 68/100 | Watch |
| 12 | XRP/USD | 0.7414 | 50.61 | +0.03% | 0.34x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00935 | 79.79 | +0.64% | 1.68x | 5277 | STRONG 90/100 | HIGH 61/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 1017.46 | 64.67 | +0.10% | 3.26x | 45052 | STRONG 87/100 | HIGH 55/100 | Watch |

**Same-run overlap:** MON/USD, ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
