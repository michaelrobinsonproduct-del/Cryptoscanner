# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T10:11:27.395357+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52092209922
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3c268341ddef3673e8102c15b7341c7248029792 (atomic ledger/results publication)
**Ledger generation:** 5562 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 4.6553 | 65.373 | 54.355 | +2.45% | -0.80% | 2.54x | 7.7 | 2026-12-27T10:11:21.129538+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SOL/USD | 60.26 | 55.191 | 58.142 | +0.57% | -0.08% | 0.75x | 1.7 | 2026-12-27T10:11:21.129538+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | XBT/USD | 49603.3 | 54.469 | 59.324 | +0.62% | -0.07% | 0.55x | 0.0 | 2026-12-27T10:11:21.129538+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | ETH/USD | 1590.38 | 53.910 | 59.495 | +0.78% | -0.15% | 0.52x | 1.9 | 2026-12-27T10:11:21.129538+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | STRK/USD | 0.0637 | 53.602 | 61.288 | +4.41% | -0.86% | 0.66x | 15.8 | 2026-12-27T10:11:21.129538+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | LTC/USD | 42.49 | 53.543 | 48.250 | +0.73% | +0.21% | 1.42x | 2.4 | 2026-12-27T10:11:21.129538+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 7 | CAP/USD | 0.108813 | 53.264 | 37.703 | +0.55% | +0.11% | 12.76x | 0.1 | 2026-12-27T10:11:21.129538+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.03904 | 51.805 | 51.202 | +1.83% | -0.15% | 1.14x | 2.6 | 2026-12-27T10:11:21.129538+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XLM/USD | 0.115909 | 50.658 | 42.806 | +0.36% | -0.19% | 1.88x | 0.8 | 2026-12-27T10:11:21.129538+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 10 | ALGO/USD | 0.10843 | 49.367 | 51.814 | +2.14% | -0.09% | 0.80x | 7.4 | 2026-12-27T10:11:21.129538+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | ZEC/USD | 805.74 | 46.221 | 55.278 | +0.26% | -0.10% | 0.14x | 3.1 | 2026-12-27T10:11:21.129538+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | LINK/USD | 7.85375 | 45.389 | 37.998 | +0.48% | -0.33% | 1.91x | 4.3 | 2026-12-27T10:11:21.129538+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 61.288 | 0.0637 | -0.86% | 0.66x |
| 2 | ETH/USD | 59.495 | 1590.38 | -0.15% | 0.52x |
| 3 | XBT/USD | 59.324 | 49603.3 | -0.07% | 0.55x |
| 4 | SOL/USD | 58.142 | 60.26 | -0.08% | 0.75x |
| 5 | ZEC/USD | 55.278 | 805.74 | -0.10% | 0.14x |
| 6 | UNI/USD | 54.355 | 4.6553 | -0.80% | 2.54x |
| 7 | ALGO/USD | 51.814 | 0.10843 | -0.09% | 0.80x |
| 8 | NIGHT/USD | 51.202 | 0.03904 | -0.15% | 1.14x |
| 9 | LTC/USD | 48.250 | 42.49 | +0.21% | 1.42x |
| 10 | XLM/USD | 42.806 | 0.115909 | -0.19% | 1.88x |
| 11 | LINK/USD | 37.998 | 7.85375 | -0.33% | 1.91x |
| 12 | CAP/USD | 37.703 | 0.108813 | +0.11% | 12.76x |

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

- Persisted scans: 5562; predictions: 53620; observations: 3358743.
- Matured sampled outcomes across 1/6/24/48h: 162514; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52092209922 · **Generation:** 5562 · **Legacy run:** 52092209922
**Main quote time:** 2026-12-27T10:11:27.395357+00:00 · **Legacy report time:** 2026-12-27T10:11:50.929469+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD | 4.6553 | 65.37 | -0.80% | 2.54x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 2 | SOL/USD | 60.26 | 55.19 | -0.08% | 0.75x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | XBT/USD | 49603.3 | 54.47 | -0.07% | 0.55x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | ETH/USD | 1590.38 | 53.91 | -0.15% | 0.52x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | STRK/USD | 0.0637 | 53.60 | -0.86% | 0.66x | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | LTC/USD ⭐ | 42.49 | 53.54 | +0.21% | 1.42x | STRONG 82/100 | HIGH 55/100 | Watch |
| 7 | CAP/USD ⭐ | 0.108813 | 53.26 | +0.11% | 12.76x | STRONG 82/100 | HIGH 60/100 | Watch |
| 8 | NIGHT/USD | 0.03904 | 51.81 | -0.15% | 1.14x | WEAK 36/100 | HIGH 68/100 | Watch |
| 9 | XLM/USD | 0.115909 | 50.66 | -0.19% | 1.88x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 10 | ALGO/USD | 0.10843 | 49.37 | -0.09% | 0.80x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 11 | ZEC/USD | 805.74 | 46.22 | -0.10% | 0.14x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | LINK/USD | 7.85375 | 45.39 | -0.33% | 1.91x | WEAK 43/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BLESS/USD | 0.011488 | 62.52 | +0.52% | 2.00x | 977 | STRONG 71/100 | EXTREME 89/100 | Do nothing |
| 2 | CAP/USD ⭐ | 0.108813 | 54.11 | +0.11% | 12.76x | 4739 | STRONG 82/100 | HIGH 60/100 | Watch |
| 3 | LTC/USD ⭐ | 42.49 | 52.01 | +0.21% | 1.42x | 8984 | STRONG 81/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LTC/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
