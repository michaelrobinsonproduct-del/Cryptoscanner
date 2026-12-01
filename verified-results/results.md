# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T16:22:52.438841+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46689786821
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 2874a042d6ae9d9394f13ccd54721cb08dc51382 (atomic ledger/results publication)
**Ledger generation:** 2609 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SPACE/USD | 0.006163 | 83.769 | 53.361 | +3.22% | +3.08% | 2.92x | 1.6 | 2026-12-01T16:22:45.517044+00:00 | Not calibrated | STRONG 97/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 2 | NEAR/USD | 3.2285 | 77.307 | 73.601 | +2.90% | -0.49% | 1.61x | 3.4 | 2026-12-01T16:22:45.517044+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XTEN/USD | 0.1445 | 76.930 | 82.699 | +8.73% | -0.68% | 0.77x | 34.6 | 2026-12-01T16:22:45.517044+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 4 | ENA/USD | 0.1085 | 70.895 | 77.304 | +4.53% | -0.37% | 0.54x | 9.2 | 2026-12-01T16:22:45.517044+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | XBT/USD | 60837.2 | 68.000 | 70.267 | +2.18% | -0.23% | 0.89x | 0.0 | 2026-12-01T16:22:45.517044+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XRP/USD | 0.95412 | 67.970 | 63.618 | +1.30% | -0.20% | 1.54x | 0.9 | 2026-12-01T16:22:45.517044+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.002923 | 66.248 | 79.833 | +4.28% | -0.95% | 0.12x | 10.3 | 2026-12-01T16:22:45.517044+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | SUI/USD | 0.6801 | 66.093 | 64.932 | +1.63% | -0.29% | 1.26x | 2.9 | 2026-12-01T16:22:45.517044+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 9 | DOT/USD | 0.6764 | 64.179 | 52.191 | +2.50% | -0.60% | 3.16x | 1.5 | 2026-12-01T16:22:45.517044+00:00 | Not calibrated | MODERATE 62/100 | HIGH 66/100 | Watch | WATCH |
| 10 | VVV/USD | 25.02 | 64.113 | 67.385 | +2.65% | -0.36% | 0.85x | 6.8 | 2026-12-01T16:22:45.517044+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 11 | ETH/USD | 1690.61 | 63.531 | 66.387 | +1.63% | -0.43% | 0.93x | 0.1 | 2026-12-01T16:22:45.517044+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 12 | PEARL/USD | 1.6878 | 63.078 | 45.397 | +1.59% | +0.54% | 3.69x | 0.6 | 2026-12-01T16:22:45.517044+00:00 | Not calibrated | STRONG 87/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XTEN/USD | 82.699 | 0.1445 | -0.68% | 0.77x |
| 2 | PUMP/USD | 79.833 | 0.002923 | -0.95% | 0.12x |
| 3 | ENA/USD | 77.304 | 0.1085 | -0.37% | 0.54x |
| 4 | NEAR/USD | 73.601 | 3.2285 | -0.49% | 1.61x |
| 5 | XBT/USD | 70.267 | 60837.2 | -0.23% | 0.89x |
| 6 | VVV/USD | 67.385 | 25.02 | -0.36% | 0.85x |
| 7 | ETH/USD | 66.387 | 1690.61 | -0.43% | 0.93x |
| 8 | SUI/USD | 64.932 | 0.6801 | -0.29% | 1.26x |
| 9 | XRP/USD | 63.618 | 0.95412 | -0.20% | 1.54x |
| 10 | SPACE/USD | 53.361 | 0.006163 | +3.08% | 2.92x |
| 11 | DOT/USD | 52.191 | 0.6764 | -0.60% | 3.16x |
| 12 | PEARL/USD | 45.397 | 1.6878 | +0.54% | 3.69x |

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

- Persisted scans: 2609; predictions: 23504; observations: 1581435.
- Matured sampled outcomes across 1/6/24/48h: 62555; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 204 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46689786821 · **Generation:** 2609 · **Legacy run:** 46689786821
**Main quote time:** 2026-12-01T16:22:52.438841+00:00 · **Legacy report time:** 2026-12-01T16:24:02.254095+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SPACE/USD | 0.006163 | 83.77 | +3.08% | 2.92x | STRONG 97/100 | VERY_HIGH 77/100 | Watch |
| 2 | NEAR/USD | 3.2285 | 77.31 | -0.49% | 1.61x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 3 | XTEN/USD | 0.1445 | 76.93 | -0.68% | 0.77x | WEAK 33/100 | VERY_HIGH 80/100 | Do nothing |
| 4 | ENA/USD | 0.1085 | 70.90 | -0.37% | 0.54x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 5 | XBT/USD | 60837.2 | 68.00 | -0.23% | 0.89x | WEAK 39/100 | HIGH 68/100 | Watch |
| 6 | XRP/USD | 0.95412 | 67.97 | -0.20% | 1.54x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 7 | PUMP/USD | 0.002923 | 66.25 | -0.95% | 0.12x | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | SUI/USD | 0.6801 | 66.09 | -0.29% | 1.26x | WEAK 43/100 | HIGH 61/100 | Watch |
| 9 | DOT/USD | 0.6764 | 64.18 | -0.60% | 3.16x | MODERATE 62/100 | HIGH 66/100 | Watch |
| 10 | VVV/USD | 25.02 | 64.11 | -0.36% | 0.85x | WEAK 37/100 | HIGH 68/100 | Watch |
| 11 | ETH/USD | 1690.61 | 63.53 | -0.43% | 0.93x | WEAK 37/100 | HIGH 68/100 | Watch |
| 12 | PEARL/USD | 1.6878 | 63.08 | +0.54% | 3.69x | STRONG 87/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
