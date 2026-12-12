# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T03:45:45.193767+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48926342555
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3324392ae741d45a7492fc9f47c10476791c0577 (atomic ledger/results publication)
**Ledger generation:** 3862 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1011 | 99.938 | 72.755 | +4.98% | +2.44% | 22.69x | 9.9 | 2026-12-12T03:45:38.036705+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 730.32 | 82.933 | 63.543 | +1.87% | +0.88% | 18.01x | 9.0 | 2026-12-12T03:45:38.036705+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XBT/USD | 47490 | 79.192 | 63.302 | +1.19% | +0.18% | 2.52x | 0.0 | 2026-12-12T03:45:38.036705+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SUI/USD | 0.5819 | 75.014 | 58.981 | +0.81% | +0.21% | 3.13x | 3.4 | 2026-12-12T03:45:38.036705+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | SYRUP/USD | 0.07067 | 67.685 | 59.840 | +5.29% | +1.64% | 0.97x | 17.0 | 2026-12-12T03:45:38.036705+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 6 | SOL/USD | 57.68 | 64.936 | 58.898 | +0.68% | +0.37% | 1.42x | 1.7 | 2026-12-12T03:45:38.036705+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.5728 | 63.114 | 55.300 | +0.27% | +0.70% | 1.43x | 3.1 | 2026-12-12T03:45:38.036705+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ETH/USD | 1457.31 | 58.347 | 59.077 | +0.59% | +0.16% | 0.85x | 0.1 | 2026-12-12T03:45:38.036705+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XRP/USD | 0.77925 | 55.833 | 59.602 | +0.67% | +0.18% | 0.54x | 0.1 | 2026-12-12T03:45:38.036705+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | DOT/USD | 0.5462 | 55.142 | 37.843 | +0.59% | +0.46% | 6.55x | 1.8 | 2026-12-12T03:45:38.036705+00:00 | Not calibrated | STRONG 83/100 | HIGH 60/100 | Watch | WATCH |
| 11 | AVAX/USD | 5.77 | 50.816 | 45.587 | +1.58% | -0.02% | 1.53x | 3.5 | 2026-12-12T03:45:38.036705+00:00 | Not calibrated | MODERATE 45/100 | HIGH 66/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0477297 | 50.700 | 54.684 | +0.95% | +0.13% | 0.54x | 0.8 | 2026-12-12T03:45:38.036705+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENA/USD | 72.755 | 0.1011 | +2.44% | 22.69x |
| 2 | ZEC/USD | 63.543 | 730.32 | +0.88% | 18.01x |
| 3 | XBT/USD | 63.302 | 47490 | +0.18% | 2.52x |
| 4 | SYRUP/USD | 59.840 | 0.07067 | +1.64% | 0.97x |
| 5 | XRP/USD | 59.602 | 0.77925 | +0.18% | 0.54x |
| 6 | ETH/USD | 59.077 | 1457.31 | +0.16% | 0.85x |
| 7 | SUI/USD | 58.981 | 0.5819 | +0.21% | 3.13x |
| 8 | SOL/USD | 58.898 | 57.68 | +0.37% | 1.42x |
| 9 | NEAR/USD | 55.300 | 2.5728 | +0.70% | 1.43x |
| 10 | XDG/USD | 54.684 | 0.0477297 | +0.13% | 0.54x |
| 11 | AVAX/USD | 45.587 | 5.77 | -0.02% | 1.53x |
| 12 | DOT/USD | 37.843 | 0.5462 | +0.46% | 6.55x |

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

- Persisted scans: 3862; predictions: 36581; observations: 2337347.
- Matured sampled outcomes across 1/6/24/48h: 105450; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 769 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48926342555 · **Generation:** 3862 · **Legacy run:** 48926342555
**Main quote time:** 2026-12-12T03:45:45.193767+00:00 · **Legacy report time:** 2026-12-12T03:46:38.864773+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1011 | 99.94 | +2.44% | 22.69x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 730.32 | 82.93 | +0.88% | 18.01x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 47490 | 79.19 | +0.18% | 2.52x | STRONG 95/100 | HIGH 55/100 | Watch |
| 4 | SUI/USD ⭐ | 0.5819 | 75.01 | +0.21% | 3.13x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SYRUP/USD | 0.07067 | 67.68 | +1.64% | 0.97x | MODERATE 59/100 | VERY_HIGH 80/100 | Watch |
| 6 | SOL/USD ⭐ | 57.68 | 64.94 | +0.37% | 1.42x | STRONG 87/100 | HIGH 55/100 | Watch |
| 7 | NEAR/USD ⭐ | 2.5728 | 63.11 | +0.70% | 1.43x | STRONG 87/100 | HIGH 55/100 | Watch |
| 8 | ETH/USD | 1457.31 | 58.35 | +0.16% | 0.85x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 9 | XRP/USD | 0.77925 | 55.83 | +0.18% | 0.54x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 10 | DOT/USD | 0.5462 | 55.14 | +0.46% | 6.55x | STRONG 83/100 | HIGH 60/100 | Watch |
| 11 | AVAX/USD | 5.77 | 50.82 | -0.02% | 1.53x | MODERATE 45/100 | HIGH 66/100 | Watch |
| 12 | XDG/USD | 0.0477297 | 50.70 | +0.13% | 0.54x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1012 | 93.04 | +2.44% | 22.69x | 3059 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 731.2 | 80.21 | +0.88% | 18.01x | 26105 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PONS/USD | 0.1367 | 74.41 | +0.15% | 1.78x | 4430 | MODERATE 62/100 | VERY_HIGH 79/100 | Watch |
| 4 | XBT/USD ⭐ | 47498.8 | 73.03 | +0.18% | 2.52x | 159189 | STRONG 92/100 | HIGH 55/100 | Watch |
| 5 | SUI/USD ⭐ | 0.5819 | 66.95 | +0.21% | 3.13x | 4872 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 6 | SOL/USD ⭐ | 57.68 | 59.48 | +0.37% | 1.42x | 36988 | STRONG 85/100 | HIGH 55/100 | Watch |
| 7 | DGAI/USD | 0.78302 | 58.36 | +1.05% | 1.27x | 37814 | MODERATE 49/100 | HIGH 67/100 | Watch |
| 8 | NEAR/USD ⭐ | 2.5752 | 57.80 | +0.70% | 1.43x | 12958 | STRONG 84/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ENA/USD, ZEC/USD, XBT/USD, SUI/USD, SOL/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
