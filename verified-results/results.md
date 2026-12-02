# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T19:13:51.953714+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46948118962
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 835bbdca9d33aac3bf9c15c3fc34947e909eb46a (atomic ledger/results publication)
**Ledger generation:** 2767 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | USELESS/USD | 0.10093 | 86.892 | 63.492 | +9.15% | +2.10% | 2.29x | 38.4 | 2026-12-02T19:13:43.657564+00:00 | Not calibrated | STRONG 83/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | MON/USD | 0.00903 | 75.798 | 72.312 | +4.76% | +0.22% | 1.24x | 11.1 | 2026-12-02T19:13:43.657564+00:00 | Not calibrated | MODERATE 68/100 | HIGH 68/100 | Watch | WATCH |
| 3 | SUI/USD | 0.6706 | 68.171 | 51.613 | +0.49% | +0.34% | 2.48x | 3.0 | 2026-12-02T19:13:43.657564+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SPACE/USD | 0.00644 | 66.718 | 67.871 | +5.26% | +0.31% | 0.73x | 1.6 | 2026-12-02T19:13:43.657564+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 5 | ETH/USD | 1672.83 | 62.414 | 59.680 | +0.67% | +0.29% | 1.13x | 0.1 | 2026-12-02T19:13:43.657564+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 6 | TAO/USD | 184.3149 | 56.420 | 57.223 | +1.48% | +0.41% | 0.71x | 6.7 | 2026-12-02T19:13:43.657564+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | CC/USD | 0.07663 | 52.645 | 49.956 | +2.16% | +0.05% | 1.24x | 1.3 | 2026-12-02T19:13:43.657564+00:00 | Not calibrated | MODERATE 51/100 | HIGH 67/100 | Watch | WATCH |
| 8 | SENT/USD | 0.026663 | 51.464 | 57.831 | +3.97% | -0.50% | 0.61x | 3.0 | 2026-12-02T19:13:43.657564+00:00 | Not calibrated | WEAK 31/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | XDG/USD | 0.0588648 | 49.667 | 48.888 | +0.31% | +0.37% | 0.89x | 0.5 | 2026-12-02T19:13:43.657564+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 10 | CSPR/USD | 0.0017292 | 48.359 | 42.948 | +2.04% | +0.79% | 1.15x | 4.0 | 2026-12-02T19:13:43.657564+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 11 | ATOM/USD | 1.1776 | 46.330 | 30.989 | +0.32% | +0.07% | 16.19x | 12.8 | 2026-12-02T19:13:43.657564+00:00 | Not calibrated | MODERATE 63/100 | HIGH 66/100 | Watch | WATCH |
| 12 | XAUT/USD | 3649.3 | 44.353 | 44.533 | +1.67% | +0.15% | 0.91x | 0.3 | 2026-12-02T19:13:43.657564+00:00 | Not calibrated | WEAK 42/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 72.312 | 0.00903 | +0.22% | 1.24x |
| 2 | SPACE/USD | 67.871 | 0.00644 | +0.31% | 0.73x |
| 3 | USELESS/USD | 63.492 | 0.10093 | +2.10% | 2.29x |
| 4 | ETH/USD | 59.680 | 1672.83 | +0.29% | 1.13x |
| 5 | SENT/USD | 57.831 | 0.026663 | -0.50% | 0.61x |
| 6 | TAO/USD | 57.223 | 184.3149 | +0.41% | 0.71x |
| 7 | SUI/USD | 51.613 | 0.6706 | +0.34% | 2.48x |
| 8 | CC/USD | 49.956 | 0.07663 | +0.05% | 1.24x |
| 9 | XDG/USD | 48.888 | 0.0588648 | +0.37% | 0.89x |
| 10 | XAUT/USD | 44.533 | 3649.3 | +0.15% | 0.91x |
| 11 | CSPR/USD | 42.948 | 0.0017292 | +0.79% | 1.15x |
| 12 | ATOM/USD | 30.989 | 1.1776 | +0.07% | 16.19x |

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

- Persisted scans: 2767; predictions: 25270; observations: 1677959.
- Matured sampled outcomes across 1/6/24/48h: 69695; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 335 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46948118962 · **Generation:** 2767 · **Legacy run:** 46948118962
**Main quote time:** 2026-12-02T19:13:51.953714+00:00 · **Legacy report time:** 2026-12-02T19:14:46.882906+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD | 0.10093 | 86.89 | +2.10% | 2.29x | STRONG 83/100 | HIGH 67/100 | Consider small entry |
| 2 | MON/USD ⭐ | 0.00903 | 75.80 | +0.22% | 1.24x | STRONG 78/100 | HIGH 68/100 | Watch |
| 3 | SUI/USD ⭐ | 0.6706 | 68.17 | +0.34% | 2.48x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 4 | SPACE/USD | 0.00644 | 66.72 | +0.31% | 0.73x | MODERATE 63/100 | VERY_HIGH 75/100 | Watch |
| 5 | ETH/USD ⭐ | 1672.83 | 62.41 | +0.29% | 1.13x | STRONG 76/100 | HIGH 62/100 | Watch |
| 6 | TAO/USD | 184.3149 | 56.42 | +0.41% | 0.71x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 7 | CC/USD | 0.07663 | 52.65 | +0.05% | 1.24x | MODERATE 51/100 | HIGH 67/100 | Watch |
| 8 | SENT/USD | 0.026663 | 51.46 | -0.50% | 0.61x | WEAK 31/100 | EXTREME 88/100 | Do nothing |
| 9 | XDG/USD | 0.0588648 | 49.67 | +0.37% | 0.89x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 10 | CSPR/USD ⭐ | 0.0017292 | 48.36 | +0.79% | 1.15x | MODERATE 69/100 | VERY_HIGH 74/100 | Watch |
| 11 | ATOM/USD | 1.1776 | 46.33 | +0.07% | 16.19x | MODERATE 63/100 | HIGH 66/100 | Watch |
| 12 | XAUT/USD | 3649.3 | 44.35 | +0.15% | 0.91x | WEAK 42/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00904 | 80.37 | +0.22% | 1.24x | 14482 | STRONG 80/100 | HIGH 68/100 | Watch |
| 2 | CSPR/USD ⭐ | 0.0017292 | 63.66 | +0.79% | 1.15x | 3655 | STRONG 77/100 | VERY_HIGH 74/100 | Watch |
| 3 | ETH/USD ⭐ | 1673.19 | 61.60 | +0.29% | 1.13x | 40416 | STRONG 76/100 | HIGH 62/100 | Watch |
| 4 | SUI/USD ⭐ | 0.6706 | 58.70 | +0.34% | 2.48x | 4354 | STRONG 94/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** MON/USD, SUI/USD, ETH/USD, CSPR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
