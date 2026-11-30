# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T21:01:28.890132+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46511931924
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** b75adeaac138df4dd103f933a85638da7fe1ae85 (atomic ledger/results publication)
**Ledger generation:** 2493 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XTEN/USD | 0.1527 | 114.179 | 92.404 | +8.92% | +5.17% | 0.68x | 6.5 | 2026-11-30T21:01:22.506940+00:00 | Not calibrated | STRONG 80/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 2 | ZEC/USD | 778 | 93.475 | 77.253 | +3.68% | +0.24% | 2.84x | 6.9 | 2026-11-30T21:01:22.506940+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NEAR/USD | 2.9618 | 66.848 | 53.785 | +0.26% | -0.39% | 3.65x | 6.1 | 2026-11-30T21:01:22.506940+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SKY/USD | 0.04929 | 65.453 | 68.206 | +5.21% | -0.60% | 1.03x | 8.1 | 2026-11-30T21:01:22.506940+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | DOT/USD | 0.6414 | 59.106 | 44.418 | +1.70% | -0.06% | 7.30x | 1.6 | 2026-11-30T21:01:22.506940+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 6 | AAVE/USD | 92.82 | 56.036 | 42.805 | +1.32% | -0.35% | 3.45x | 5.4 | 2026-11-30T21:01:22.506940+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 7 | TRUMP/USD | 0.7331 | 53.174 | 55.341 | +3.40% | -0.38% | 0.97x | 8.2 | 2026-11-30T21:01:22.506940+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 8 | XDG/USD | 0.0578102 | 51.593 | 57.819 | +0.65% | -0.30% | 0.53x | 0.3 | 2026-11-30T21:01:22.506940+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | UNI/USD | 4.6626 | 48.606 | 34.571 | +0.30% | -0.19% | 3.00x | 7.3 | 2026-11-30T21:01:22.506940+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 10 | AVAX/USD | 6.404 | 35.073 | 44.609 | +0.28% | -0.14% | 0.12x | 4.7 | 2026-11-30T21:01:22.506940+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XTEN/USD | 92.404 | 0.1527 | +5.17% | 0.68x |
| 2 | ZEC/USD | 77.253 | 778 | +0.24% | 2.84x |
| 3 | SKY/USD | 68.206 | 0.04929 | -0.60% | 1.03x |
| 4 | XDG/USD | 57.819 | 0.0578102 | -0.30% | 0.53x |
| 5 | TRUMP/USD | 55.341 | 0.7331 | -0.38% | 0.97x |
| 6 | NEAR/USD | 53.785 | 2.9618 | -0.39% | 3.65x |
| 7 | AVAX/USD | 44.609 | 6.404 | -0.14% | 0.12x |
| 8 | DOT/USD | 44.418 | 0.6414 | -0.06% | 7.30x |
| 9 | AAVE/USD | 42.805 | 92.82 | -0.35% | 3.45x |
| 10 | UNI/USD | 34.571 | 4.6626 | -0.19% | 3.00x |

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

- Persisted scans: 2493; predictions: 22226; observations: 1510678.
- Matured sampled outcomes across 1/6/24/48h: 57957; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46511931924 · **Generation:** 2493 · **Legacy run:** 46511931924
**Main quote time:** 2026-11-30T21:01:28.890132+00:00 · **Legacy report time:** 2026-11-30T21:02:36.048623+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XTEN/USD | 0.1527 | 114.18 | +5.17% | 0.68x | STRONG 80/100 | VERY_HIGH 80/100 | Watch |
| 2 | ZEC/USD ⭐ | 778 | 93.48 | +0.24% | 2.84x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD | 2.9618 | 66.85 | -0.39% | 3.65x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 4 | SKY/USD | 0.04929 | 65.45 | -0.60% | 1.03x | WEAK 43/100 | VERY_HIGH 73/100 | Watch |
| 5 | DOT/USD | 0.6414 | 59.11 | -0.06% | 7.30x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 6 | AAVE/USD | 92.82 | 56.04 | -0.35% | 3.45x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 7 | TRUMP/USD | 0.7331 | 53.17 | -0.38% | 0.97x | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing |
| 8 | XDG/USD | 0.0578102 | 51.59 | -0.30% | 0.53x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | UNI/USD | 4.6626 | 48.61 | -0.19% | 3.00x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 10 | AVAX/USD | 6.404 | 35.07 | -0.14% | 0.12x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 779.46 | 97.03 | +0.24% | 2.84x | 24419 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
