# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T22:22:26.358725+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52016576439
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e328a5fdce4f21081197b815933b8519ecaf1563 (atomic ledger/results publication)
**Ledger generation:** 5513 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 181.6819 | 90.436 | 83.661 | +4.58% | -1.07% | 2.21x | 6.8 | 2026-12-26T22:22:22.063926+00:00 | Not calibrated | STRONG 75/100 | HIGH 65/100 | Watch | WATCH |
| 2 | ANTS/USD | 0.548 | 83.129 | 73.532 | +10.35% | -0.27% | 2.10x | 7.3 | 2026-12-26T22:22:22.063926+00:00 | Not calibrated | STRONG 72/100 | HIGH 66/100 | Watch | WATCH |
| 3 | CAP/USD | 0.108125 | 58.269 | 57.648 | +3.19% | +0.15% | 0.99x | 0.1 | 2026-12-26T22:22:22.063926+00:00 | Not calibrated | MODERATE 49/100 | HIGH 67/100 | Watch | WATCH |
| 4 | FUN/USD | 0.00887 | 46.040 | 47.589 | +3.14% | -0.11% | 0.90x | 11.3 | 2026-12-26T22:22:22.063926+00:00 | Not calibrated | WEAK 23/100 | EXTREME 86/100 | Do nothing | WATCH |
| 5 | CC/USD | 0.09057 | 45.039 | 48.735 | +2.10% | -0.49% | 0.88x | 5.5 | 2026-12-26T22:22:22.063926+00:00 | Not calibrated | WEAK 28/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | UNI/USD | 4.4969 | 43.812 | 39.639 | +0.58% | -0.22% | 1.53x | 4.7 | 2026-12-26T22:22:22.063926+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |
| 7 | VVV/USD | 33.171 | 42.934 | 50.270 | +2.24% | +0.03% | 0.25x | 8.1 | 2026-12-26T22:22:22.063926+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.03801 | 34.233 | 37.244 | +0.56% | -0.18% | 0.79x | 5.3 | 2026-12-26T22:22:22.063926+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 83.661 | 181.6819 | -1.07% | 2.21x |
| 2 | ANTS/USD | 73.532 | 0.548 | -0.27% | 2.10x |
| 3 | CAP/USD | 57.648 | 0.108125 | +0.15% | 0.99x |
| 4 | VVV/USD | 50.270 | 33.171 | +0.03% | 0.25x |
| 5 | CC/USD | 48.735 | 0.09057 | -0.49% | 0.88x |
| 6 | FUN/USD | 47.589 | 0.00887 | -0.11% | 0.90x |
| 7 | UNI/USD | 39.639 | 4.4969 | -0.22% | 1.53x |
| 8 | NIGHT/USD | 37.244 | 0.03801 | -0.18% | 0.79x |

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

- Persisted scans: 5513; predictions: 53292; observations: 3329151.
- Matured sampled outcomes across 1/6/24/48h: 161110; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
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

**Writer:** 52016576439 · **Generation:** 5513 · **Legacy run:** 52016576439
**Main quote time:** 2026-12-26T22:22:26.358725+00:00 · **Legacy report time:** 2026-12-26T22:22:54.007906+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 181.6819 | 90.44 | -1.07% | 2.21x | STRONG 75/100 | HIGH 65/100 | Watch |
| 2 | ANTS/USD | 0.548 | 83.13 | -0.27% | 2.10x | STRONG 72/100 | HIGH 66/100 | Watch |
| 3 | CAP/USD | 0.108125 | 58.27 | +0.15% | 0.99x | MODERATE 49/100 | HIGH 67/100 | Watch |
| 4 | FUN/USD | 0.00887 | 46.04 | -0.11% | 0.90x | WEAK 23/100 | EXTREME 86/100 | Do nothing |
| 5 | CC/USD | 0.09057 | 45.04 | -0.49% | 0.88x | WEAK 28/100 | HIGH 68/100 | Do nothing |
| 6 | UNI/USD | 4.4969 | 43.81 | -0.22% | 1.53x | WEAK 42/100 | HIGH 61/100 | Watch |
| 7 | VVV/USD | 33.171 | 42.93 | +0.03% | 0.25x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |
| 8 | NIGHT/USD | 0.03801 | 34.23 | -0.18% | 0.79x | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing |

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
