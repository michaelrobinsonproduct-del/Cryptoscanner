# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T12:19:23.096366+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48543534104
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 22bf3edc373200b8ff212d95502fb4e8c280f14d (atomic ledger/results publication)
**Ledger generation:** 3675 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 579; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 26.066 | 91.843 | 85.078 | +4.87% | +0.82% | 1.26x | 8.1 | 2026-12-10T12:19:17.255009+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 2 | FET/USD | 0.0914 | 81.301 | 69.422 | +5.18% | +0.88% | 1.75x | 21.9 | 2026-12-10T12:19:17.255009+00:00 | Not calibrated | STRONG 76/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | TRUST/USD | 0.07986 | 63.184 | 49.999 | +3.85% | +2.64% | 1.00x | 28.8 | 2026-12-10T12:19:17.255009+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | DOT/USD | 0.5425 | 61.862 | 48.330 | +0.74% | -0.29% | 5.75x | 3.7 | 2026-12-10T12:19:17.255009+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 5 | TAO/USD | 151.0196 | 53.861 | 56.518 | +0.60% | -0.30% | 0.89x | 5.3 | 2026-12-10T12:19:17.255009+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | PEARL/USD | 1.4845 | 53.551 | 42.613 | +3.19% | -0.07% | 2.13x | 25.0 | 2026-12-10T12:19:17.255009+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 7 | CAP/USD | 0.094686 | 38.771 | 38.964 | +1.67% | -0.08% | 1.02x | 30.1 | 2026-12-10T12:19:17.255009+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 8 | XDC/USD | 0.02445 | 34.568 | 38.135 | +2.17% | +0.33% | 0.48x | 20.5 | 2026-12-10T12:19:17.255009+00:00 | Not calibrated | WEAK 37/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 85.078 | 26.066 | +0.82% | 1.26x |
| 2 | FET/USD | 69.422 | 0.0914 | +0.88% | 1.75x |
| 3 | TAO/USD | 56.518 | 151.0196 | -0.30% | 0.89x |
| 4 | TRUST/USD | 49.999 | 0.07986 | +2.64% | 1.00x |
| 5 | DOT/USD | 48.330 | 0.5425 | -0.29% | 5.75x |
| 6 | PEARL/USD | 42.613 | 1.4845 | -0.07% | 2.13x |
| 7 | CAP/USD | 38.964 | 0.094686 | -0.08% | 1.02x |
| 8 | XDC/USD | 38.135 | 0.02445 | +0.33% | 0.48x |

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

- Persisted scans: 3675; predictions: 34498; observations: 2226076.
- Matured sampled outcomes across 1/6/24/48h: 97307; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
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

**Writer:** 48543534104 · **Generation:** 3675 · **Legacy run:** 48543534104
**Main quote time:** 2026-12-10T12:19:23.096366+00:00 · **Legacy report time:** 2026-12-10T12:19:56.866364+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.066 | 91.84 | +0.82% | 1.26x | STRONG 91/100 | HIGH 55/100 | Watch |
| 2 | FET/USD ⭐ | 0.0914 | 81.30 | +0.88% | 1.75x | STRONG 86/100 | HIGH 67/100 | Consider small entry |
| 3 | TRUST/USD | 0.07986 | 63.18 | +2.64% | 1.00x | MODERATE 52/100 | VERY_HIGH 74/100 | Watch |
| 4 | DOT/USD | 0.5425 | 61.86 | -0.29% | 5.75x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 5 | TAO/USD | 151.0196 | 53.86 | -0.30% | 0.89x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 6 | PEARL/USD | 1.4845 | 53.55 | -0.07% | 2.13x | MODERATE 47/100 | VERY_HIGH 78/100 | Watch |
| 7 | CAP/USD | 0.094686 | 38.77 | -0.08% | 1.02x | WEAK 19/100 | VERY_HIGH 80/100 | Do nothing |
| 8 | XDC/USD | 0.02445 | 34.57 | +0.33% | 0.48x | WEAK 37/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.09 | 88.53 | +0.82% | 1.26x | 11806 | STRONG 84/100 | HIGH 61/100 | Watch |
| 2 | FET/USD ⭐ | 0.0915 | 84.12 | +0.88% | 1.75x | 6627 | STRONG 87/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** VVV/USD, FET/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
