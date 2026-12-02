# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T08:43:44.646514+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46843325579
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** c4c513ad458c69464ae27eb39b22501716aaf343 (atomic ledger/results publication)
**Ledger generation:** 2707 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00943 | 95.291 | 76.071 | +9.40% | +2.16% | 1.84x | 21.2 | 2026-12-02T08:43:36.415891+00:00 | Not calibrated | STRONG 83/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | QNT/USD | 151.84 | 89.101 | 76.589 | +5.89% | +1.13% | 1.69x | 6.6 | 2026-12-02T08:43:36.415891+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | FIGHT/USD | 0.02679 | 81.780 | 75.827 | +7.12% | +0.96% | 1.12x | 37.6 | 2026-12-02T08:43:36.415891+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | TRX/USD | 0.29128 | 64.644 | 48.857 | +1.04% | +0.16% | 4.78x | 1.4 | 2026-12-02T08:43:36.415891+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SUSHI/USD | 0.1537 | 62.947 | 60.481 | +4.70% | +0.26% | 1.12x | 6.5 | 2026-12-02T08:43:36.415891+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | ETH/USD | 1683.92 | 57.254 | 64.352 | +1.34% | +0.11% | 0.23x | 0.1 | 2026-12-02T08:43:36.415891+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0596712 | 55.869 | 64.798 | +1.69% | -0.02% | 0.12x | 0.1 | 2026-12-02T08:43:36.415891+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | SOL/USD | 73 | 54.275 | 60.019 | +0.81% | +0.04% | 0.41x | 1.4 | 2026-12-02T08:43:36.415891+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XAUT/USD | 3614.8 | 53.741 | 37.633 | +0.71% | +0.22% | 30.89x | 0.3 | 2026-12-02T08:43:36.415891+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 10 | SUI/USD | 0.6748 | 53.347 | 60.733 | +1.12% | +0.31% | 0.11x | 1.5 | 2026-12-02T08:43:36.415891+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XBT/USD | 60142 | 53.261 | 60.928 | +0.85% | +0.00% | 0.23x | 0.0 | 2026-12-02T08:43:36.415891+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | CC/USD | 0.07527 | 32.629 | 34.731 | +0.35% | -0.19% | 0.88x | 4.0 | 2026-12-02T08:43:36.415891+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | QNT/USD | 76.589 | 151.84 | +1.13% | 1.69x |
| 2 | MON/USD | 76.071 | 0.00943 | +2.16% | 1.84x |
| 3 | FIGHT/USD | 75.827 | 0.02679 | +0.96% | 1.12x |
| 4 | XDG/USD | 64.798 | 0.0596712 | -0.02% | 0.12x |
| 5 | ETH/USD | 64.352 | 1683.92 | +0.11% | 0.23x |
| 6 | XBT/USD | 60.928 | 60142 | +0.00% | 0.23x |
| 7 | SUI/USD | 60.733 | 0.6748 | +0.31% | 0.11x |
| 8 | SUSHI/USD | 60.481 | 0.1537 | +0.26% | 1.12x |
| 9 | SOL/USD | 60.019 | 73 | +0.04% | 0.41x |
| 10 | TRX/USD | 48.857 | 0.29128 | +0.16% | 4.78x |
| 11 | XAUT/USD | 37.633 | 3614.8 | +0.22% | 30.89x |
| 12 | CC/USD | 34.731 | 0.07527 | -0.19% | 0.88x |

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

- Persisted scans: 2707; predictions: 24581; observations: 1641313.
- Matured sampled outcomes across 1/6/24/48h: 66867; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 291 (sampled only; not a success-rate estimate).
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

**Writer:** 46843325579 · **Generation:** 2707 · **Legacy run:** 46843325579
**Main quote time:** 2026-12-02T08:43:44.646514+00:00 · **Legacy report time:** 2026-12-02T08:44:58.104389+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00943 | 95.29 | +2.16% | 1.84x | STRONG 93/100 | HIGH 67/100 | Consider small entry |
| 2 | QNT/USD ⭐ | 151.84 | 89.10 | +1.13% | 1.69x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | FIGHT/USD | 0.02679 | 81.78 | +0.96% | 1.12x | MODERATE 61/100 | VERY_HIGH 74/100 | Watch |
| 4 | TRX/USD | 0.29128 | 64.64 | +0.16% | 4.78x | STRONG 77/100 | HIGH 55/100 | Watch |
| 5 | SUSHI/USD | 0.1537 | 62.95 | +0.26% | 1.12x | MODERATE 66/100 | VERY_HIGH 74/100 | Watch |
| 6 | ETH/USD | 1683.92 | 57.25 | +0.11% | 0.23x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 7 | XDG/USD | 0.0596712 | 55.87 | -0.02% | 0.12x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | SOL/USD | 73 | 54.28 | +0.04% | 0.41x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 9 | XAUT/USD | 3614.8 | 53.74 | +0.22% | 30.89x | STRONG 82/100 | HIGH 60/100 | Watch |
| 10 | SUI/USD | 0.6748 | 53.35 | +0.31% | 0.11x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 11 | XBT/USD | 60142 | 53.26 | +0.00% | 0.23x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 12 | CC/USD | 0.07527 | 32.63 | -0.19% | 0.88x | WEAK 21/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00943 | 86.85 | +2.16% | 1.84x | 9459 | STRONG 88/100 | HIGH 67/100 | Consider small entry |
| 2 | QNT/USD ⭐ | 151.45 | 81.80 | +1.13% | 1.69x | 5885 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 3 | PONS/USD | 0.1202 | 73.29 | +2.30% | 1.65x | 1992 | STRONG 77/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** MON/USD, QNT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
