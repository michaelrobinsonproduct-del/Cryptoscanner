# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T14:18:30.479763+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46900322497
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 9146438340b7d171aede5d3689d387566b116008 (atomic ledger/results publication)
**Ledger generation:** 2738 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SPACE/USD | 0.006484 | 72.616 | 70.198 | +5.98% | +2.24% | 0.12x | 6.2 | 2026-12-02T14:18:23.731085+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | QNT/USD | 148.58 | 70.041 | 60.714 | +3.61% | -1.13% | 3.02x | 6.7 | 2026-12-02T14:18:23.731085+00:00 | Not calibrated | MODERATE 65/100 | HIGH 65/100 | Watch | WATCH |
| 3 | MON/USD | 0.00905 | 66.919 | 67.176 | +4.99% | +0.90% | 0.52x | 22.1 | 2026-12-02T14:18:23.731085+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | TRX/USD | 0.292736 | 64.007 | 50.163 | +1.55% | -0.23% | 4.11x | 0.5 | 2026-12-02T14:18:23.731085+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SUI/USD | 0.6704 | 62.488 | 52.081 | +0.46% | -0.92% | 3.27x | 3.0 | 2026-12-02T14:18:23.731085+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 6 | BLESS/USD | 0.016466 | 61.631 | 53.832 | +4.47% | +2.06% | 0.75x | 33.1 | 2026-12-02T14:18:23.731085+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | BILL/USD | 0.004444 | 57.407 | 55.778 | +4.22% | +0.41% | 0.96x | 9.0 | 2026-12-02T14:18:23.731085+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | SENT/USD | 0.026849 | 53.617 | 59.163 | +4.69% | -0.72% | 0.81x | 10.1 | 2026-12-02T14:18:23.731085+00:00 | Not calibrated | WEAK 27/100 | EXTREME 86/100 | Do nothing | WATCH |
| 9 | XDG/USD | 0.059125 | 52.290 | 55.289 | +0.76% | -0.74% | 1.07x | 0.3 | 2026-12-02T14:18:23.731085+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 10 | CC/USD | 0.0777 | 48.083 | 57.556 | +3.59% | -0.56% | 0.33x | 6.4 | 2026-12-02T14:18:23.731085+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | PEPE/USD | 3.472e-06 | 46.858 | 41.723 | +0.46% | -0.94% | 1.99x | 5.8 | 2026-12-02T14:18:23.731085+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 12 | FIL/USD | 0.5355 | 42.939 | 54.409 | +3.74% | -1.51% | 0.61x | 7.5 | 2026-12-02T14:18:23.731085+00:00 | Not calibrated | WEAK 26/100 | EXTREME 85/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SPACE/USD | 70.198 | 0.006484 | +2.24% | 0.12x |
| 2 | MON/USD | 67.176 | 0.00905 | +0.90% | 0.52x |
| 3 | QNT/USD | 60.714 | 148.58 | -1.13% | 3.02x |
| 4 | SENT/USD | 59.163 | 0.026849 | -0.72% | 0.81x |
| 5 | CC/USD | 57.556 | 0.0777 | -0.56% | 0.33x |
| 6 | BILL/USD | 55.778 | 0.004444 | +0.41% | 0.96x |
| 7 | XDG/USD | 55.289 | 0.059125 | -0.74% | 1.07x |
| 8 | FIL/USD | 54.409 | 0.5355 | -1.51% | 0.61x |
| 9 | BLESS/USD | 53.832 | 0.016466 | +2.06% | 0.75x |
| 10 | SUI/USD | 52.081 | 0.6704 | -0.92% | 3.27x |
| 11 | TRX/USD | 50.163 | 0.292736 | -0.23% | 4.11x |
| 12 | PEPE/USD | 41.723 | 3.472e-06 | -0.94% | 1.99x |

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

- Persisted scans: 2738; predictions: 24922; observations: 1660254.
- Matured sampled outcomes across 1/6/24/48h: 68362; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 319 (sampled only; not a success-rate estimate).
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

**Writer:** 46900322497 · **Generation:** 2738 · **Legacy run:** 46900322497
**Main quote time:** 2026-12-02T14:18:30.479763+00:00 · **Legacy report time:** 2026-12-02T14:19:45.159661+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SPACE/USD | 0.006484 | 72.62 | +2.24% | 0.12x | MODERATE 66/100 | VERY_HIGH 82/100 | Watch |
| 2 | QNT/USD | 148.58 | 70.04 | -1.13% | 3.02x | MODERATE 65/100 | HIGH 65/100 | Watch |
| 3 | MON/USD | 0.00905 | 66.92 | +0.90% | 0.52x | MODERATE 53/100 | VERY_HIGH 82/100 | Watch |
| 4 | TRX/USD | 0.292736 | 64.01 | -0.23% | 4.11x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 5 | SUI/USD | 0.6704 | 62.49 | -0.92% | 3.27x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 6 | BLESS/USD | 0.016466 | 61.63 | +2.06% | 0.75x | MODERATE 51/100 | VERY_HIGH 82/100 | Watch |
| 7 | BILL/USD | 0.004444 | 57.41 | +0.41% | 0.96x | MODERATE 59/100 | VERY_HIGH 74/100 | Watch |
| 8 | SENT/USD | 0.026849 | 53.62 | -0.72% | 0.81x | WEAK 27/100 | EXTREME 86/100 | Do nothing |
| 9 | XDG/USD | 0.059125 | 52.29 | -0.74% | 1.07x | WEAK 36/100 | HIGH 68/100 | Watch |
| 10 | CC/USD | 0.0777 | 48.08 | -0.56% | 0.33x | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | PEPE/USD | 3.472e-06 | 46.86 | -0.94% | 1.99x | WEAK 43/100 | HIGH 61/100 | Watch |
| 12 | FIL/USD | 0.5355 | 42.94 | -1.51% | 0.61x | WEAK 26/100 | EXTREME 85/100 | Do nothing |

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
