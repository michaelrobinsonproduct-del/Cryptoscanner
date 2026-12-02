# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T18:28:25.463993+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46939686509
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 3c9737a21bc705eab12d0fb105929d3f3c962df9 (atomic ledger/results publication)
**Ledger generation:** 2763 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | USELESS/USD | 0.10034 | 84.447 | 70.623 | +8.51% | +0.81% | 1.98x | 22.9 | 2026-12-02T18:28:17.601151+00:00 | Not calibrated | STRONG 77/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | PIEVERSE/USD | 2.9707 | 80.049 | 63.178 | +4.66% | +0.74% | 2.32x | 20.2 | 2026-12-02T18:28:17.601151+00:00 | Not calibrated | STRONG 85/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | SPACE/USD | 0.006646 | 71.634 | 72.222 | +8.63% | +0.16% | 0.86x | 9.0 | 2026-12-02T18:28:17.601151+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |
| 4 | TAO/USD | 183.1019 | 64.358 | 52.102 | +0.81% | -0.55% | 2.54x | 5.8 | 2026-12-02T18:28:17.601151+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SENT/USD | 0.026805 | 56.620 | 59.778 | +4.52% | +0.38% | 0.49x | 6.7 | 2026-12-02T18:28:17.601151+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | PONS/USD | 0.1207 | 49.721 | 52.894 | +4.32% | +0.41% | 0.48x | 16.6 | 2026-12-02T18:28:17.601151+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | PENGU/USD | 0.00445 | 48.581 | 35.258 | +0.61% | -0.34% | 47.43x | 2.2 | 2026-12-02T18:28:17.601151+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 8 | MON/USD | 0.00883 | 48.389 | 49.810 | +2.44% | +0.23% | 0.74x | 22.7 | 2026-12-02T18:28:17.601151+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 9 | CC/USD | 0.07694 | 44.126 | 50.949 | +2.57% | -0.18% | 0.41x | 5.2 | 2026-12-02T18:28:17.601151+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.291027 | 38.567 | 46.620 | +0.95% | -0.03% | 0.21x | 0.4 | 2026-12-02T18:28:17.601151+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | LINK/USD | 8.93127 | 37.801 | 47.911 | +0.29% | -0.20% | 0.09x | 3.2 | 2026-12-02T18:28:17.601151+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XAUT/USD | 3640 | 33.043 | 42.726 | +1.41% | -0.07% | 0.07x | 0.3 | 2026-12-02T18:28:17.601151+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SPACE/USD | 72.222 | 0.006646 | +0.16% | 0.86x |
| 2 | USELESS/USD | 70.623 | 0.10034 | +0.81% | 1.98x |
| 3 | PIEVERSE/USD | 63.178 | 2.9707 | +0.74% | 2.32x |
| 4 | SENT/USD | 59.778 | 0.026805 | +0.38% | 0.49x |
| 5 | PONS/USD | 52.894 | 0.1207 | +0.41% | 0.48x |
| 6 | TAO/USD | 52.102 | 183.1019 | -0.55% | 2.54x |
| 7 | CC/USD | 50.949 | 0.07694 | -0.18% | 0.41x |
| 8 | MON/USD | 49.810 | 0.00883 | +0.23% | 0.74x |
| 9 | LINK/USD | 47.911 | 8.93127 | -0.20% | 0.09x |
| 10 | TRX/USD | 46.620 | 0.291027 | -0.03% | 0.21x |
| 11 | XAUT/USD | 42.726 | 3640 | -0.07% | 0.07x |
| 12 | PENGU/USD | 35.258 | 0.00445 | -0.34% | 47.43x |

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

- Persisted scans: 2763; predictions: 25222; observations: 1675519.
- Matured sampled outcomes across 1/6/24/48h: 69470; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 330 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46939686509 · **Generation:** 2763 · **Legacy run:** 46939686509
**Main quote time:** 2026-12-02T18:28:25.463993+00:00 · **Legacy report time:** 2026-12-02T18:29:15.379219+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.10034 | 84.45 | +0.81% | 1.98x | STRONG 87/100 | HIGH 67/100 | Consider small entry |
| 2 | PIEVERSE/USD ⭐ | 2.9707 | 80.05 | +0.74% | 2.32x | STRONG 95/100 | HIGH 67/100 | Consider small entry |
| 3 | SPACE/USD | 0.006646 | 71.63 | +0.16% | 0.86x | MODERATE 56/100 | HIGH 67/100 | Watch |
| 4 | TAO/USD | 183.1019 | 64.36 | -0.55% | 2.54x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 5 | SENT/USD | 0.026805 | 56.62 | +0.38% | 0.49x | MODERATE 58/100 | VERY_HIGH 82/100 | Watch |
| 6 | PONS/USD | 0.1207 | 49.72 | +0.41% | 0.48x | MODERATE 50/100 | EXTREME 88/100 | Do nothing |
| 7 | PENGU/USD | 0.00445 | 48.58 | -0.34% | 47.43x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 8 | MON/USD | 0.00883 | 48.39 | +0.23% | 0.74x | WEAK 44/100 | VERY_HIGH 82/100 | Watch |
| 9 | CC/USD | 0.07694 | 44.13 | -0.18% | 0.41x | WEAK 27/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | TRX/USD | 0.291027 | 38.57 | -0.03% | 0.21x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | LINK/USD | 8.93127 | 37.80 | -0.20% | 0.09x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XAUT/USD | 3640 | 33.04 | -0.07% | 0.07x | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD ⭐ | 2.9724 | 83.87 | +0.74% | 2.32x | 4873 | STRONG 97/100 | HIGH 67/100 | Consider small entry |
| 2 | USELESS/USD ⭐ | 0.10043 | 80.59 | +0.81% | 1.98x | 3577 | STRONG 85/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** USELESS/USD, PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
