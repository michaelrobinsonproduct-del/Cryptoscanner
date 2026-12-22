# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T14:53:20.190796+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51087140663
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9bc6e7b0465ca61c8361b185ddd25eda478747c8 (atomic ledger/results publication)
**Ledger generation:** 5031 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 589; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10231 | 91.016 | 92.609 | +6.14% | -0.14% | 0.91x | 10.8 | 2026-12-22T14:53:13.675923+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15208 | 80.260 | 70.916 | +2.98% | -0.10% | 1.98x | 9.9 | 2026-12-22T14:53:13.675923+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 3 | CAP/USD | 0.098234 | 71.158 | 49.916 | +2.85% | +1.25% | 4.03x | 5.9 | 2026-12-22T14:53:13.675923+00:00 | Not calibrated | STRONG 91/100 | HIGH 60/100 | Consider small entry | WATCH |
| 4 | HYPE/USD | 65.42 | 67.735 | 56.157 | +0.38% | -0.68% | 3.04x | 3.1 | 2026-12-22T14:53:13.675923+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 45340.3 | 60.896 | 60.317 | +0.76% | -0.01% | 1.06x | 0.0 | 2026-12-22T14:53:13.675923+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.72795 | 54.248 | 54.750 | +3.33% | +0.06% | 0.92x | 23.7 | 2026-12-22T14:53:13.675923+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | CC/USD | 0.08221 | 50.582 | 53.350 | +2.43% | +0.60% | 0.42x | 4.9 | 2026-12-22T14:53:13.675923+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | DCR/USD | 7.455 | 48.113 | 43.776 | +2.12% | -0.44% | 1.65x | 4.0 | 2026-12-22T14:53:13.675923+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | LTC/USD | 42.04 | 47.089 | 52.433 | +0.91% | -0.40% | 0.67x | 4.8 | 2026-12-22T14:53:13.675923+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | BNB/USD | 443.45 | 42.843 | 38.916 | +0.56% | -0.13% | 1.46x | 3.6 | 2026-12-22T14:53:13.675923+00:00 | Not calibrated | WEAK 41/100 | HIGH 61/100 | Watch | WATCH |
| 11 | TRX/USD | 0.278837 | 41.589 | 49.883 | +0.50% | +0.02% | 0.16x | 0.5 | 2026-12-22T14:53:13.675923+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | CRV/USD | 0.13044 | 33.699 | 34.844 | +1.01% | -0.18% | 0.97x | 10.0 | 2026-12-22T14:53:13.675923+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 92.609 | 0.10231 | -0.14% | 0.91x |
| 2 | ONDO/USD | 70.916 | 0.15208 | -0.10% | 1.98x |
| 3 | XBT/USD | 60.317 | 45340.3 | -0.01% | 1.06x |
| 4 | HYPE/USD | 56.157 | 65.42 | -0.68% | 3.04x |
| 5 | DGAI/USD | 54.750 | 0.72795 | +0.06% | 0.92x |
| 6 | CC/USD | 53.350 | 0.08221 | +0.60% | 0.42x |
| 7 | LTC/USD | 52.433 | 42.04 | -0.40% | 0.67x |
| 8 | CAP/USD | 49.916 | 0.098234 | +1.25% | 4.03x |
| 9 | TRX/USD | 49.883 | 0.278837 | +0.02% | 0.16x |
| 10 | DCR/USD | 43.776 | 7.455 | -0.44% | 1.65x |
| 11 | BNB/USD | 38.916 | 443.45 | -0.13% | 1.46x |
| 12 | CRV/USD | 34.844 | 0.13044 | -0.18% | 0.97x |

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

- Persisted scans: 5031; predictions: 49017; observations: 3039261.
- Matured sampled outcomes across 1/6/24/48h: 143412; gap abstentions: 48996. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1002 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51087140663 · **Generation:** 5031 · **Legacy run:** 51087140663
**Main quote time:** 2026-12-22T14:53:20.190796+00:00 · **Legacy report time:** 2026-12-22T14:54:01.144340+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10231 | 91.02 | -0.14% | 0.91x | MODERATE 46/100 | VERY_HIGH 74/100 | Watch |
| 2 | ONDO/USD | 0.15208 | 80.26 | -0.10% | 1.98x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 3 | CAP/USD ⭐ | 0.098234 | 71.16 | +1.25% | 4.03x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 4 | HYPE/USD | 65.42 | 67.73 | -0.68% | 3.04x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 45340.3 | 60.90 | -0.01% | 1.06x | WEAK 40/100 | HIGH 68/100 | Watch |
| 6 | DGAI/USD | 0.72795 | 54.25 | +0.06% | 0.92x | WEAK 37/100 | VERY_HIGH 74/100 | Watch |
| 7 | CC/USD | 0.08221 | 50.58 | +0.60% | 0.42x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 8 | DCR/USD | 7.455 | 48.11 | -0.44% | 1.65x | WEAK 44/100 | VERY_HIGH 73/100 | Watch |
| 9 | LTC/USD | 42.04 | 47.09 | -0.40% | 0.67x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | BNB/USD | 443.45 | 42.84 | -0.13% | 1.46x | WEAK 41/100 | HIGH 61/100 | Watch |
| 11 | TRX/USD | 0.278837 | 41.59 | +0.02% | 0.16x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |
| 12 | CRV/USD | 0.13044 | 33.70 | -0.18% | 0.97x | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.098234 | 73.92 | +1.25% | 4.03x | 4816 | STRONG 100/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
