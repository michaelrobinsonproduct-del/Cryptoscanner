# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T12:56:33.831365+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48305626953
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a592569735549c915118ff0ca7d3283648706431 (atomic ledger/results publication)
**Ledger generation:** 3546 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 62.79 | 108.955 | 94.354 | +5.85% | -0.08% | 11.77x | 3.2 | 2026-12-09T12:56:26.417766+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XBT/USD | 49683.6 | 106.646 | 89.788 | +5.05% | +0.37% | 6.09x | 1.2 | 2026-12-09T12:56:26.417766+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SOL/USD | 61.9 | 95.717 | 80.231 | +3.72% | +0.10% | 19.84x | 1.6 | 2026-12-09T12:56:26.417766+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ETH/USD | 1473.84 | 92.076 | 75.650 | +3.18% | +0.29% | 7.49x | 3.3 | 2026-12-09T12:56:26.417766+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XRP/USD | 0.81086 | 91.543 | 73.669 | +2.83% | +0.57% | 5.18x | 2.3 | 2026-12-09T12:56:26.417766+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | LTC/USD | 35.92 | 74.448 | 71.851 | +2.80% | +0.34% | 1.09x | 5.6 | 2026-12-09T12:56:26.417766+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ANTS/USD | 0.3204 | 71.045 | 75.895 | +6.30% | -2.08% | 1.55x | 6.2 | 2026-12-09T12:56:26.417766+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 8 | LINK/USD | 7.45558 | 70.275 | 70.632 | +2.61% | +0.30% | 0.81x | 5.3 | 2026-12-09T12:56:26.417766+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 9 | HBAR/USD | 0.04839 | 68.526 | 48.415 | +1.72% | +1.02% | 9.32x | 4.1 | 2026-12-09T12:56:26.417766+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 10 | XLM/USD | 0.123547 | 68.098 | 55.944 | +1.88% | +0.27% | 2.08x | 2.8 | 2026-12-09T12:56:26.417766+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 11 | APE/USD | 0.04414 | 67.257 | 65.935 | +9.61% | +1.80% | 0.23x | 22.7 | 2026-12-09T12:56:26.417766+00:00 | Not calibrated | MODERATE 54/100 | EXTREME 87/100 | Do nothing | WATCH |
| 12 | XDG/USD | 0.0494846 | 60.433 | 64.133 | +1.98% | +0.58% | 0.34x | 4.2 | 2026-12-09T12:56:26.417766+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 94.354 | 62.79 | -0.08% | 11.77x |
| 2 | XBT/USD | 89.788 | 49683.6 | +0.37% | 6.09x |
| 3 | SOL/USD | 80.231 | 61.9 | +0.10% | 19.84x |
| 4 | ANTS/USD | 75.895 | 0.3204 | -2.08% | 1.55x |
| 5 | ETH/USD | 75.650 | 1473.84 | +0.29% | 7.49x |
| 6 | XRP/USD | 73.669 | 0.81086 | +0.57% | 5.18x |
| 7 | LTC/USD | 71.851 | 35.92 | +0.34% | 1.09x |
| 8 | LINK/USD | 70.632 | 7.45558 | +0.30% | 0.81x |
| 9 | APE/USD | 65.935 | 0.04414 | +1.80% | 0.23x |
| 10 | XDG/USD | 64.133 | 0.0494846 | +0.58% | 0.34x |
| 11 | XLM/USD | 55.944 | 0.123547 | +0.27% | 2.08x |
| 12 | HBAR/USD | 48.415 | 0.04839 | +1.02% | 9.32x |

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

- Persisted scans: 3546; predictions: 33280; observations: 2149099.
- Matured sampled outcomes across 1/6/24/48h: 93600; gap abstentions: 36013. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48305626953 · **Generation:** 3546 · **Legacy run:** 48305626953
**Main quote time:** 2026-12-09T12:56:33.831365+00:00 · **Legacy report time:** 2026-12-09T12:57:12.123849+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 62.79 | 108.95 | -0.08% | 11.77x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | XBT/USD ⭐ | 49683.6 | 106.65 | +0.37% | 6.09x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 61.9 | 95.72 | +0.10% | 19.84x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD ⭐ | 1473.84 | 92.08 | +0.29% | 7.49x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XRP/USD ⭐ | 0.81086 | 91.54 | +0.57% | 5.18x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | LTC/USD ⭐ | 35.92 | 74.45 | +0.34% | 1.09x | STRONG 82/100 | HIGH 62/100 | Watch |
| 7 | ANTS/USD | 0.3204 | 71.05 | -2.08% | 1.55x | MODERATE 56/100 | VERY_HIGH 70/100 | Do nothing |
| 8 | LINK/USD | 7.45558 | 70.27 | +0.30% | 0.81x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 9 | HBAR/USD | 0.04839 | 68.53 | +1.02% | 9.32x | STRONG 89/100 | HIGH 55/100 | Watch |
| 10 | XLM/USD | 0.123547 | 68.10 | +0.27% | 2.08x | STRONG 89/100 | HIGH 55/100 | Watch |
| 11 | APE/USD | 0.04414 | 67.26 | +1.80% | 0.23x | MODERATE 54/100 | EXTREME 87/100 | Do nothing |
| 12 | XDG/USD | 0.0494846 | 60.43 | +0.58% | 0.34x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 61.9 | 100.00 | +0.10% | 19.84x | 42967 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XBT/USD ⭐ | 49610.9 | 100.00 | +0.37% | 6.09x | 141752 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.81004 | 91.77 | +0.57% | 5.18x | 28171 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1472.15 | 89.34 | +0.29% | 7.49x | 47678 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | LTC/USD ⭐ | 35.92 | 75.91 | +0.34% | 1.09x | 13782 | STRONG 83/100 | HIGH 62/100 | Watch |
| 6 | DRV/USD | 0.32017 | 74.42 | +0.06% | 1.29x | 2695 | MODERATE 62/100 | HIGH 60/100 | Watch |
| 7 | ZEC/USD | 787.06 | 72.75 | +0.07% | 1.98x | 20813 | STRONG 71/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XBT/USD, SOL/USD, ETH/USD, XRP/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
