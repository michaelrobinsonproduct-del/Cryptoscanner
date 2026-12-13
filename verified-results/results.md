# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T21:01:30.678473+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49162578704
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 421c054a6111bb5b5634264992406f5f01e12176 (atomic ledger/results publication)
**Ledger generation:** 4040 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.93 | 79.698 | 84.554 | +4.45% | +0.08% | 0.47x | 3.2 | 2026-12-13T21:01:22.264342+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | UNI/USD | 3.9934 | 70.815 | 79.025 | +5.46% | +0.29% | 0.03x | 6.0 | 2026-12-13T21:01:22.264342+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ZEC/USD | 729.26 | 70.085 | 67.916 | +2.14% | -0.18% | 1.31x | 4.1 | 2026-12-13T21:01:22.264342+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SOL/USD | 57.92 | 69.766 | 64.314 | +1.45% | +0.03% | 1.53x | 1.7 | 2026-12-13T21:01:22.264342+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XRP/USD | 0.79074 | 63.701 | 66.707 | +1.74% | -0.02% | 0.71x | 1.0 | 2026-12-13T21:01:22.264342+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.5186 | 57.794 | 65.665 | +1.84% | -0.26% | 0.34x | 4.4 | 2026-12-13T21:01:22.264342+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | KAS/USD | 0.02423 | 57.459 | 68.679 | +8.75% | -0.65% | 0.20x | 24.8 | 2026-12-13T21:01:22.264342+00:00 | Not calibrated | WEAK 24/100 | EXTREME 93/100 | Do nothing | WATCH |
| 8 | ETH/USD | 1478.25 | 57.374 | 64.927 | +1.42% | +0.04% | 0.23x | 0.1 | 2026-12-13T21:01:22.264342+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XMR/USD | 348.35 | 55.446 | 56.961 | +1.11% | +1.00% | 0.35x | 0.9 | 2026-12-13T21:01:22.264342+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XBT/USD | 47936.9 | 55.330 | 59.904 | +0.70% | -0.03% | 0.56x | 0.0 | 2026-12-13T21:01:22.264342+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.276273 | 52.256 | 43.609 | +1.29% | -0.08% | 1.90x | 1.6 | 2026-12-13T21:01:22.264342+00:00 | Not calibrated | MODERATE 46/100 | HIGH 66/100 | Watch | WATCH |
| 12 | XLM/USD | 0.123617 | 48.629 | 47.164 | +0.57% | -0.17% | 1.23x | 0.1 | 2026-12-13T21:01:22.264342+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 84.554 | 61.93 | +0.08% | 0.47x |
| 2 | UNI/USD | 79.025 | 3.9934 | +0.29% | 0.03x |
| 3 | KAS/USD | 68.679 | 0.02423 | -0.65% | 0.20x |
| 4 | ZEC/USD | 67.916 | 729.26 | -0.18% | 1.31x |
| 5 | XRP/USD | 66.707 | 0.79074 | -0.02% | 0.71x |
| 6 | NEAR/USD | 65.665 | 2.5186 | -0.26% | 0.34x |
| 7 | ETH/USD | 64.927 | 1478.25 | +0.04% | 0.23x |
| 8 | SOL/USD | 64.314 | 57.92 | +0.03% | 1.53x |
| 9 | XBT/USD | 59.904 | 47936.9 | -0.03% | 0.56x |
| 10 | XMR/USD | 56.961 | 348.35 | +1.00% | 0.35x |
| 11 | XLM/USD | 47.164 | 0.123617 | -0.17% | 1.23x |
| 12 | TRX/USD | 43.609 | 0.276273 | -0.08% | 1.90x |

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

- Persisted scans: 4040; predictions: 38708; observations: 2444436.
- Matured sampled outcomes across 1/6/24/48h: 114043; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 969 (sampled only; not a success-rate estimate).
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

**Writer:** 49162578704 · **Generation:** 4040 · **Legacy run:** 49162578704
**Main quote time:** 2026-12-13T21:01:30.678473+00:00 · **Legacy report time:** 2026-12-13T21:02:11.534373+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 61.93 | 79.70 | +0.08% | 0.47x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 2 | UNI/USD | 3.9934 | 70.81 | +0.29% | 0.03x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 3 | ZEC/USD | 729.26 | 70.08 | -0.18% | 1.31x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 4 | SOL/USD | 57.92 | 69.77 | +0.03% | 1.53x | STRONG 70/100 | HIGH 55/100 | Watch |
| 5 | XRP/USD | 0.79074 | 63.70 | -0.02% | 0.71x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 6 | NEAR/USD | 2.5186 | 57.79 | -0.26% | 0.34x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | KAS/USD | 0.02423 | 57.46 | -0.65% | 0.20x | WEAK 24/100 | EXTREME 93/100 | Do nothing |
| 8 | ETH/USD | 1478.25 | 57.37 | +0.04% | 0.23x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 9 | XMR/USD | 348.35 | 55.45 | +1.00% | 0.35x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 10 | XBT/USD | 47936.9 | 55.33 | -0.03% | 0.56x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | TRX/USD | 0.276273 | 52.26 | -0.08% | 1.90x | MODERATE 46/100 | HIGH 66/100 | Watch |
| 12 | XLM/USD | 0.123617 | 48.63 | -0.17% | 1.23x | WEAK 34/100 | HIGH 68/100 | Do nothing |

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
