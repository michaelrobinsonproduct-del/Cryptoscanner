# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T15:09:11.290514+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46910145376
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 9bd8fda0d788e4cb78f6193700291f8b7d8ad147 (atomic ledger/results publication)
**Ledger generation:** 2743 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SENT/USD | 0.027305 | 92.476 | 76.431 | +6.47% | +0.21% | 5.47x | 0.4 | 2026-12-02T15:09:02.933995+00:00 | Not calibrated | STRONG 100/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | SPACE/USD | 0.006758 | 75.192 | 55.782 | +10.46% | +0.88% | 2.61x | 41.4 | 2026-12-02T15:09:02.933995+00:00 | Not calibrated | STRONG 78/100 | EXTREME 89/100 | Do nothing | WATCH |
| 3 | BILL/USD | 0.004524 | 69.436 | 67.960 | +6.10% | +0.58% | 0.86x | 11.1 | 2026-12-02T15:09:02.933995+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 4 | TAO/USD | 182.4217 | 66.164 | 50.529 | +0.43% | +0.13% | 3.12x | 6.5 | 2026-12-02T15:09:02.933995+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 5 | CC/USD | 0.07778 | 56.950 | 58.291 | +3.69% | +0.17% | 0.78x | 6.4 | 2026-12-02T15:09:02.933995+00:00 | Not calibrated | MODERATE 48/100 | HIGH 67/100 | Watch | WATCH |
| 6 | PNUT/USD | 0.02935 | 56.031 | 61.612 | +6.11% | -0.17% | 0.53x | 24.0 | 2026-12-02T15:09:02.933995+00:00 | Not calibrated | WEAK 23/100 | EXTREME 100/100 | Do nothing | WATCH |
| 7 | MON/USD | 0.00904 | 55.877 | 66.725 | +4.87% | -1.73% | 0.78x | 22.1 | 2026-12-02T15:09:02.933995+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 8 | QNT/USD | 148.41 | 55.236 | 60.233 | +3.49% | -0.13% | 0.56x | 6.1 | 2026-12-02T15:09:02.933995+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | TRX/USD | 0.292092 | 53.411 | 48.013 | +1.32% | -0.10% | 1.59x | 1.2 | 2026-12-02T15:09:02.933995+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 10 | PAXG/USD | 3646.83 | 50.984 | 46.613 | +1.65% | -0.24% | 1.56x | 1.0 | 2026-12-02T15:09:02.933995+00:00 | Not calibrated | MODERATE 45/100 | HIGH 66/100 | Watch | WATCH |
| 11 | BAT/USD | 0.07337 | 48.694 | 32.195 | +0.53% | +0.30% | 3.72x | 5.5 | 2026-12-02T15:09:02.933995+00:00 | Not calibrated | STRONG 79/100 | HIGH 67/100 | Watch | WATCH |
| 12 | SUI/USD | 0.669 | 46.987 | 51.735 | +0.25% | -0.15% | 0.60x | 1.5 | 2026-12-02T15:09:02.933995+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SENT/USD | 76.431 | 0.027305 | +0.21% | 5.47x |
| 2 | BILL/USD | 67.960 | 0.004524 | +0.58% | 0.86x |
| 3 | MON/USD | 66.725 | 0.00904 | -1.73% | 0.78x |
| 4 | PNUT/USD | 61.612 | 0.02935 | -0.17% | 0.53x |
| 5 | QNT/USD | 60.233 | 148.41 | -0.13% | 0.56x |
| 6 | CC/USD | 58.291 | 0.07778 | +0.17% | 0.78x |
| 7 | SPACE/USD | 55.782 | 0.006758 | +0.88% | 2.61x |
| 8 | SUI/USD | 51.735 | 0.669 | -0.15% | 0.60x |
| 9 | TAO/USD | 50.529 | 182.4217 | +0.13% | 3.12x |
| 10 | TRX/USD | 48.013 | 0.292092 | -0.10% | 1.59x |
| 11 | PAXG/USD | 46.613 | 3646.83 | -0.24% | 1.56x |
| 12 | BAT/USD | 32.195 | 0.07337 | +0.30% | 3.72x |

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

- Persisted scans: 2743; predictions: 24982; observations: 1663309.
- Matured sampled outcomes across 1/6/24/48h: 68602; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 324 (sampled only; not a success-rate estimate).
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

**Writer:** 46910145376 · **Generation:** 2743 · **Legacy run:** 46910145376
**Main quote time:** 2026-12-02T15:09:11.290514+00:00 · **Legacy report time:** 2026-12-02T15:10:22.948262+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD | 0.027305 | 92.48 | +0.21% | 5.47x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | SPACE/USD ⭐ | 0.006758 | 75.19 | +0.88% | 2.61x | STRONG 88/100 | EXTREME 89/100 | Do nothing |
| 3 | BILL/USD | 0.004524 | 69.44 | +0.58% | 0.86x | MODERATE 60/100 | VERY_HIGH 80/100 | Watch |
| 4 | TAO/USD | 182.4217 | 66.16 | +0.13% | 3.12x | STRONG 78/100 | HIGH 55/100 | Watch |
| 5 | CC/USD | 0.07778 | 56.95 | +0.17% | 0.78x | MODERATE 48/100 | HIGH 67/100 | Watch |
| 6 | PNUT/USD | 0.02935 | 56.03 | -0.17% | 0.53x | WEAK 23/100 | EXTREME 100/100 | Do nothing |
| 7 | MON/USD | 0.00904 | 55.88 | -1.73% | 0.78x | WEAK 23/100 | VERY_HIGH 84/100 | Do nothing |
| 8 | QNT/USD | 148.41 | 55.24 | -0.13% | 0.56x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | TRX/USD | 0.292092 | 53.41 | -0.10% | 1.59x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 10 | PAXG/USD | 3646.83 | 50.98 | -0.24% | 1.56x | MODERATE 45/100 | HIGH 66/100 | Watch |
| 11 | BAT/USD | 0.07337 | 48.69 | +0.30% | 3.72x | STRONG 79/100 | HIGH 67/100 | Watch |
| 12 | SUI/USD | 0.669 | 46.99 | -0.15% | 0.60x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | EVAA/USD | 14.85 | 95.24 | +4.11% | 3.01x | 11981 | STRONG 93/100 | VERY_HIGH 77/100 | Watch |
| 2 | SPACE/USD ⭐ | 0.006756 | 84.73 | +1.94% | 3.12x | 4515 | STRONG 92/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** SPACE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
