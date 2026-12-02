# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T08:23:07.373647+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46840237797
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** e5ae3451d66b124326e402745b533c6ca8d35eb7 (atomic ledger/results publication)
**Ledger generation:** 2705 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | QNT/USD | 151.15 | 89.542 | 73.316 | +5.40% | +0.25% | 7.89x | 5.3 | 2026-12-02T08:22:59.579791+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | MON/USD | 0.00924 | 82.245 | 81.007 | +7.19% | -1.49% | 1.87x | 10.8 | 2026-12-02T08:22:59.579791+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 3 | XDG/USD | 0.0597729 | 81.336 | 65.854 | +1.86% | +0.10% | 3.23x | 0.5 | 2026-12-02T08:22:59.579791+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ETH/USD | 1683.65 | 77.943 | 63.674 | +1.32% | -0.15% | 3.17x | 1.2 | 2026-12-02T08:22:59.579791+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 60229.2 | 76.050 | 61.951 | +0.99% | -0.18% | 6.26x | 0.0 | 2026-12-02T08:22:59.579791+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SOL/USD | 73.07 | 75.082 | 60.696 | +0.91% | -0.12% | 4.17x | 1.4 | 2026-12-02T08:22:59.579791+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SUI/USD | 0.6752 | 75.052 | 61.966 | +1.18% | -0.38% | 108.50x | 1.5 | 2026-12-02T08:22:59.579791+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XRP/USD | 0.95071 | 71.953 | 57.917 | +0.45% | -0.19% | 5.40x | 0.5 | 2026-12-02T08:22:59.579791+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 9 | TRX/USD | 0.291064 | 64.399 | 48.983 | +0.97% | +0.08% | 3.06x | 0.0 | 2026-12-02T08:22:59.579791+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 10 | LINK/USD | 8.97464 | 59.550 | 58.136 | +0.78% | -0.17% | 1.23x | 4.6 | 2026-12-02T08:22:59.579791+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 11 | XLM/USD | 0.123723 | 58.127 | 51.340 | +0.27% | -0.13% | 1.74x | 3.3 | 2026-12-02T08:22:59.579791+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 12 | BNB/USD | 569.25 | 54.440 | 40.560 | +0.65% | -0.22% | 2.78x | 1.8 | 2026-12-02T08:22:59.579791+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 81.007 | 0.00924 | -1.49% | 1.87x |
| 2 | QNT/USD | 73.316 | 151.15 | +0.25% | 7.89x |
| 3 | XDG/USD | 65.854 | 0.0597729 | +0.10% | 3.23x |
| 4 | ETH/USD | 63.674 | 1683.65 | -0.15% | 3.17x |
| 5 | SUI/USD | 61.966 | 0.6752 | -0.38% | 108.50x |
| 6 | XBT/USD | 61.951 | 60229.2 | -0.18% | 6.26x |
| 7 | SOL/USD | 60.696 | 73.07 | -0.12% | 4.17x |
| 8 | LINK/USD | 58.136 | 8.97464 | -0.17% | 1.23x |
| 9 | XRP/USD | 57.917 | 0.95071 | -0.19% | 5.40x |
| 10 | XLM/USD | 51.340 | 0.123723 | -0.13% | 1.74x |
| 11 | TRX/USD | 48.983 | 0.291064 | +0.08% | 3.06x |
| 12 | BNB/USD | 40.560 | 569.25 | -0.22% | 2.78x |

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

- Persisted scans: 2705; predictions: 24557; observations: 1640091.
- Matured sampled outcomes across 1/6/24/48h: 66780; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 46840237797 · **Generation:** 2705 · **Legacy run:** 46840237797
**Main quote time:** 2026-12-02T08:23:07.373647+00:00 · **Legacy report time:** 2026-12-02T08:24:01.259883+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD ⭐ | 151.15 | 89.54 | +0.25% | 7.89x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | MON/USD | 0.00924 | 82.25 | -1.49% | 1.87x | MODERATE 56/100 | VERY_HIGH 71/100 | Do nothing |
| 3 | XDG/USD ⭐ | 0.0597729 | 81.34 | +0.10% | 3.23x | STRONG 96/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD | 1683.65 | 77.94 | -0.15% | 3.17x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 60229.2 | 76.05 | -0.18% | 6.26x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 6 | SOL/USD | 73.07 | 75.08 | -0.12% | 4.17x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 7 | SUI/USD | 0.6752 | 75.05 | -0.38% | 108.50x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 8 | XRP/USD | 0.95071 | 71.95 | -0.19% | 5.40x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 9 | TRX/USD ⭐ | 0.291064 | 64.40 | +0.08% | 3.06x | STRONG 87/100 | HIGH 55/100 | Watch |
| 10 | LINK/USD | 8.97464 | 59.55 | -0.17% | 1.23x | WEAK 40/100 | HIGH 68/100 | Watch |
| 11 | XLM/USD | 0.123723 | 58.13 | -0.13% | 1.74x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 12 | BNB/USD | 569.25 | 54.44 | -0.22% | 2.78x | MODERATE 57/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD ⭐ | 151.15 | 88.01 | +0.25% | 7.89x | 5673 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XDG/USD ⭐ | 0.0597729 | 81.34 | +0.10% | 3.23x | 6772 | STRONG 96/100 | HIGH 55/100 | Watch |
| 3 | TRX/USD ⭐ | 0.291068 | 64.14 | +0.08% | 3.06x | 5108 | STRONG 87/100 | HIGH 55/100 | Watch |

**Same-run overlap:** QNT/USD, XDG/USD, TRX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
