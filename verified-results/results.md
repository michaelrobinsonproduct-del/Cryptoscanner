# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T12:53:17.652783+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46885008917
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 1c5c84ec9a7eff4b966399714c33652eb0055d21 (atomic ledger/results publication)
**Ledger generation:** 2730 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1684.14 | 67.762 | 64.445 | +1.35% | +0.20% | 1.23x | 0.1 | 2026-12-02T12:53:09.649887+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 2 | QNT/USD | 149.72 | 63.984 | 66.981 | +4.41% | +0.01% | 0.69x | 5.3 | 2026-12-02T12:53:09.649887+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | SENT/USD | 0.026934 | 62.591 | 64.894 | +5.03% | +1.04% | 0.25x | 3.0 | 2026-12-02T12:53:09.649887+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | SUI/USD | 0.673 | 62.075 | 57.183 | +0.85% | -0.03% | 1.50x | 3.0 | 2026-12-02T12:53:09.649887+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 5 | MON/USD | 0.00902 | 62.010 | 70.188 | +4.64% | -1.20% | 0.78x | 11.1 | 2026-12-02T12:53:09.649887+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 6 | ZEUS/USD | 0.00534 | 60.690 | 60.081 | +5.95% | +0.95% | 0.58x | 38.0 | 2026-12-02T12:53:09.649887+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | RARE/USD | 0.01119 | 60.411 | 63.229 | +7.80% | -0.53% | 0.99x | 26.8 | 2026-12-02T12:53:09.649887+00:00 | Not calibrated | WEAK 25/100 | EXTREME 92/100 | Do nothing | WATCH |
| 8 | LINK/USD | 8.97313 | 58.419 | 57.190 | +0.76% | -0.01% | 1.13x | 2.6 | 2026-12-02T12:53:09.649887+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XBT/USD | 59973.7 | 58.318 | 58.952 | +0.57% | -0.02% | 0.95x | 0.0 | 2026-12-02T12:53:09.649887+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | XAUT/USD | 3631.5 | 56.571 | 41.185 | +1.18% | +0.08% | 26.93x | 0.3 | 2026-12-02T12:53:09.649887+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0590978 | 50.979 | 56.213 | +0.71% | -0.11% | 0.53x | 0.0 | 2026-12-02T12:53:09.649887+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | PIEVERSE/USD | 2.9962 | 47.734 | 61.572 | +5.56% | -0.90% | 0.07x | 37.2 | 2026-12-02T12:53:09.649887+00:00 | Not calibrated | WEAK 14/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 70.188 | 0.00902 | -1.20% | 0.78x |
| 2 | QNT/USD | 66.981 | 149.72 | +0.01% | 0.69x |
| 3 | SENT/USD | 64.894 | 0.026934 | +1.04% | 0.25x |
| 4 | ETH/USD | 64.445 | 1684.14 | +0.20% | 1.23x |
| 5 | RARE/USD | 63.229 | 0.01119 | -0.53% | 0.99x |
| 6 | PIEVERSE/USD | 61.572 | 2.9962 | -0.90% | 0.07x |
| 7 | ZEUS/USD | 60.081 | 0.00534 | +0.95% | 0.58x |
| 8 | XBT/USD | 58.952 | 59973.7 | -0.02% | 0.95x |
| 9 | LINK/USD | 57.190 | 8.97313 | -0.01% | 1.13x |
| 10 | SUI/USD | 57.183 | 0.673 | -0.03% | 1.50x |
| 11 | XDG/USD | 56.213 | 0.0590978 | -0.11% | 0.53x |
| 12 | XAUT/USD | 41.185 | 3631.5 | +0.08% | 26.93x |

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

- Persisted scans: 2730; predictions: 24826; observations: 1655366.
- Matured sampled outcomes across 1/6/24/48h: 67961; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 312 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46885008917 · **Generation:** 2730 · **Legacy run:** 46885008917
**Main quote time:** 2026-12-02T12:53:17.652783+00:00 · **Legacy report time:** 2026-12-02T12:54:23.522175+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1684.14 | 67.76 | +0.20% | 1.23x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 2 | QNT/USD | 149.72 | 63.98 | +0.01% | 0.69x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 3 | SENT/USD | 0.026934 | 62.59 | +1.04% | 0.25x | MODERATE 61/100 | VERY_HIGH 82/100 | Watch |
| 4 | SUI/USD | 0.673 | 62.08 | -0.03% | 1.50x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 5 | MON/USD | 0.00902 | 62.01 | -1.20% | 0.78x | WEAK 31/100 | VERY_HIGH 78/100 | Do nothing |
| 6 | ZEUS/USD | 0.00534 | 60.69 | +0.95% | 0.58x | MODERATE 45/100 | VERY_HIGH 82/100 | Watch |
| 7 | RARE/USD | 0.01119 | 60.41 | -0.53% | 0.99x | WEAK 25/100 | EXTREME 92/100 | Do nothing |
| 8 | LINK/USD | 8.97313 | 58.42 | -0.01% | 1.13x | WEAK 39/100 | HIGH 68/100 | Watch |
| 9 | XBT/USD | 59973.7 | 58.32 | -0.02% | 0.95x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 10 | XAUT/USD | 3631.5 | 56.57 | +0.08% | 26.93x | STRONG 73/100 | HIGH 60/100 | Watch |
| 11 | XDG/USD | 0.0590978 | 50.98 | -0.11% | 0.53x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | PIEVERSE/USD | 2.9962 | 47.73 | -0.90% | 0.07x | WEAK 14/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SPACE/USD | 0.006304 | 71.77 | +1.48% | 6.15x | 4593 | STRONG 86/100 | VERY_HIGH 73/100 | Watch |
| 2 | ETH/USD ⭐ | 1684.03 | 69.57 | +0.20% | 1.23x | 44661 | STRONG 70/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
