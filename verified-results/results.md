# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T12:47:13.765857+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50297107321
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d4812b2799c461997c2329d817d418ae42253718 (atomic ledger/results publication)
**Ledger generation:** 4587 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 64.67 | 93.262 | 77.641 | +3.46% | +0.12% | 5.20x | 3.1 | 2026-12-18T12:47:05.302827+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.002633 | 83.744 | 66.456 | +4.48% | +0.46% | 17.22x | 7.6 | 2026-12-18T12:47:05.302827+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | LINK/USD | 7.56569 | 78.497 | 62.822 | +1.56% | +0.13% | 3.02x | 3.1 | 2026-12-18T12:47:05.302827+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.2618 | 76.951 | 61.288 | +1.44% | +0.13% | 10.62x | 7.5 | 2026-12-18T12:47:05.302827+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5633 | 65.172 | 60.761 | +0.95% | +0.23% | 1.33x | 1.8 | 2026-12-18T12:47:05.302827+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0459451 | 61.318 | 57.288 | +0.70% | +0.05% | 1.38x | 0.3 | 2026-12-18T12:47:05.302827+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 7 | CC/USD | 0.07575 | 60.681 | 63.637 | +3.50% | -0.24% | 0.82x | 1.3 | 2026-12-18T12:47:05.302827+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.10407 | 60.083 | 63.981 | +1.97% | +0.13% | 0.54x | 9.6 | 2026-12-18T12:47:05.302827+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | PIEVERSE/USD | 4.1881 | 59.131 | 60.689 | +5.53% | -0.34% | 1.01x | 24.6 | 2026-12-18T12:47:05.302827+00:00 | Not calibrated | WEAK 30/100 | EXTREME 85/100 | Do nothing | WATCH |
| 10 | VVV/USD | 26.588 | 55.897 | 56.314 | +1.92% | +0.50% | 0.71x | 7.9 | 2026-12-18T12:47:05.302827+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ICP/USD | 1.447 | 48.505 | 35.003 | +0.35% | -0.07% | 2.38x | 6.9 | 2026-12-18T12:47:05.302827+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 12 | TRX/USD | 0.281197 | 45.690 | 48.175 | +1.07% | +0.10% | 0.70x | 0.6 | 2026-12-18T12:47:05.302827+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 77.641 | 64.67 | +0.12% | 5.20x |
| 2 | PUMP/USD | 66.456 | 0.002633 | +0.46% | 17.22x |
| 3 | ALGO/USD | 63.981 | 0.10407 | +0.13% | 0.54x |
| 4 | CC/USD | 63.637 | 0.07575 | -0.24% | 0.82x |
| 5 | LINK/USD | 62.822 | 7.56569 | +0.13% | 3.02x |
| 6 | NEAR/USD | 61.288 | 2.2618 | +0.13% | 10.62x |
| 7 | SUI/USD | 60.761 | 0.5633 | +0.23% | 1.33x |
| 8 | PIEVERSE/USD | 60.689 | 4.1881 | -0.34% | 1.01x |
| 9 | XDG/USD | 57.288 | 0.0459451 | +0.05% | 1.38x |
| 10 | VVV/USD | 56.314 | 26.588 | +0.50% | 0.71x |
| 11 | TRX/USD | 48.175 | 0.281197 | +0.10% | 0.70x |
| 12 | ICP/USD | 35.003 | 1.447 | -0.07% | 2.38x |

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

- Persisted scans: 4587; predictions: 44913; observations: 2772123.
- Matured sampled outcomes across 1/6/24/48h: 134501; gap abstentions: 41123. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50297107321 · **Generation:** 4587 · **Legacy run:** 50297107321
**Main quote time:** 2026-12-18T12:47:13.765857+00:00 · **Legacy report time:** 2026-12-18T12:47:51.013325+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 64.67 | 93.26 | +0.12% | 5.20x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | PUMP/USD ⭐ | 0.002633 | 83.74 | +0.46% | 17.22x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | LINK/USD ⭐ | 7.56569 | 78.50 | +0.13% | 3.02x | STRONG 94/100 | HIGH 55/100 | Watch |
| 4 | NEAR/USD ⭐ | 2.2618 | 76.95 | +0.13% | 10.62x | STRONG 93/100 | HIGH 55/100 | Watch |
| 5 | SUI/USD ⭐ | 0.5633 | 65.17 | +0.23% | 1.33x | STRONG 88/100 | HIGH 55/100 | Watch |
| 6 | XDG/USD | 0.0459451 | 61.32 | +0.05% | 1.38x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 7 | CC/USD | 0.07575 | 60.68 | -0.24% | 0.82x | WEAK 35/100 | HIGH 68/100 | Watch |
| 8 | ALGO/USD | 0.10407 | 60.08 | +0.13% | 0.54x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 9 | PIEVERSE/USD | 4.1881 | 59.13 | -0.34% | 1.01x | WEAK 30/100 | EXTREME 85/100 | Do nothing |
| 10 | VVV/USD | 26.588 | 55.90 | +0.50% | 0.71x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 11 | ICP/USD | 1.447 | 48.51 | -0.07% | 2.38x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 12 | TRX/USD | 0.281197 | 45.69 | +0.10% | 0.70x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 64.69 | 92.95 | +0.12% | 5.20x | 15704 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | PUMP/USD ⭐ | 0.002633 | 84.69 | +0.46% | 17.22x | 3175 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | LINK/USD ⭐ | 7.56569 | 74.09 | +0.13% | 3.02x | 5859 | STRONG 92/100 | HIGH 55/100 | Watch |
| 4 | NEAR/USD ⭐ | 2.2618 | 70.55 | +0.13% | 10.62x | 14616 | STRONG 90/100 | HIGH 55/100 | Watch |
| 5 | SUI/USD ⭐ | 0.5633 | 61.84 | +0.23% | 1.33x | 7965 | STRONG 86/100 | HIGH 55/100 | Watch |

**Same-run overlap:** HYPE/USD, PUMP/USD, LINK/USD, NEAR/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
