# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T23:41:03.263252+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51687195129
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8108c6426468a74fd12ca4ce558c3f367f98e7dc (atomic ledger/results publication)
**Ledger generation:** 5322 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LIGHTER/USD | 2.58 | 101.625 | 76.922 | +11.83% | +1.94% | 6.39x | 7.8 | 2026-12-24T23:40:57.331620+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | ENA/USD | 0.1311 | 89.473 | 79.516 | +4.05% | +0.54% | 1.73x | 7.6 | 2026-12-24T23:40:57.331620+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XBT/USD | 49278.4 | 84.492 | 88.852 | +4.84% | +0.41% | 0.36x | 0.0 | 2026-12-24T23:40:57.331620+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XRP/USD | 0.81003 | 83.642 | 86.960 | +4.62% | +0.18% | 0.58x | 0.7 | 2026-12-24T23:40:57.331620+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | HYPE/USD | 70.44 | 83.448 | 78.024 | +3.39% | +0.33% | 1.38x | 1.4 | 2026-12-24T23:40:57.331620+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SOL/USD | 61.22 | 79.098 | 77.741 | +3.48% | +0.33% | 0.97x | 3.3 | 2026-12-24T23:40:57.331620+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 7 | LINK/USD | 7.93709 | 78.148 | 73.152 | +2.94% | +0.11% | 1.45x | 4.3 | 2026-12-24T23:40:57.331620+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XLM/USD | 0.119895 | 77.450 | 76.874 | +4.07% | +0.46% | 0.83x | 2.8 | 2026-12-24T23:40:57.331620+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 9 | CC/USD | 0.08238 | 73.879 | 64.793 | +4.28% | +1.12% | 1.35x | 1.2 | 2026-12-24T23:40:57.331620+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 10 | XMR/USD | 386.44 | 72.585 | 69.437 | +2.17% | +0.10% | 1.27x | 1.6 | 2026-12-24T23:40:57.331620+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 11 | ETH/USD | 1561.71 | 71.292 | 72.030 | +2.44% | +0.29% | 0.78x | 0.1 | 2026-12-24T23:40:57.331620+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 12 | MON/USD | 0.00893 | 68.663 | 74.373 | +6.82% | +0.22% | 0.32x | 11.2 | 2026-12-24T23:40:57.331620+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 88.852 | 49278.4 | +0.41% | 0.36x |
| 2 | XRP/USD | 86.960 | 0.81003 | +0.18% | 0.58x |
| 3 | ENA/USD | 79.516 | 0.1311 | +0.54% | 1.73x |
| 4 | HYPE/USD | 78.024 | 70.44 | +0.33% | 1.38x |
| 5 | SOL/USD | 77.741 | 61.22 | +0.33% | 0.97x |
| 6 | LIGHTER/USD | 76.922 | 2.58 | +1.94% | 6.39x |
| 7 | XLM/USD | 76.874 | 0.119895 | +0.46% | 0.83x |
| 8 | MON/USD | 74.373 | 0.00893 | +0.22% | 0.32x |
| 9 | LINK/USD | 73.152 | 7.93709 | +0.11% | 1.45x |
| 10 | ETH/USD | 72.030 | 1561.71 | +0.29% | 0.78x |
| 11 | XMR/USD | 69.437 | 386.44 | +0.10% | 1.27x |
| 12 | CC/USD | 64.793 | 0.08238 | +1.12% | 1.35x |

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

- Persisted scans: 5322; predictions: 51606; observations: 3213977.
- Matured sampled outcomes across 1/6/24/48h: 153243; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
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

**Writer:** 51687195129 · **Generation:** 5322 · **Legacy run:** 51687195129
**Main quote time:** 2026-12-24T23:41:03.263252+00:00 · **Legacy report time:** 2026-12-24T23:41:31.723303+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LIGHTER/USD ⭐ | 2.58 | 101.62 | +1.94% | 6.39x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.1311 | 89.47 | +0.54% | 1.73x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD | 49278.4 | 84.49 | +0.41% | 0.36x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 4 | XRP/USD | 0.81003 | 83.64 | +0.18% | 0.58x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 5 | HYPE/USD ⭐ | 70.44 | 83.45 | +0.33% | 1.38x | STRONG 97/100 | HIGH 55/100 | Watch |
| 6 | SOL/USD | 61.22 | 79.10 | +0.33% | 0.97x | STRONG 70/100 | HIGH 62/100 | Watch |
| 7 | LINK/USD ⭐ | 7.93709 | 78.15 | +0.11% | 1.45x | STRONG 84/100 | HIGH 55/100 | Watch |
| 8 | XLM/USD | 0.119895 | 77.45 | +0.46% | 0.83x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 9 | CC/USD ⭐ | 0.08238 | 73.88 | +1.12% | 1.35x | STRONG 92/100 | HIGH 60/100 | Watch |
| 10 | XMR/USD | 386.44 | 72.59 | +0.10% | 1.27x | MODERATE 61/100 | HIGH 55/100 | Watch |
| 11 | ETH/USD | 1561.71 | 71.29 | +0.29% | 0.78x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 12 | MON/USD | 0.00893 | 68.66 | +0.22% | 0.32x | MODERATE 59/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1312 | 89.52 | +0.54% | 1.73x | 7063 | STRONG 95/100 | HIGH 61/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 70.43 | 89.33 | +0.33% | 1.38x | 12995 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | LIGHTER/USD ⭐ | 2.58 | 87.30 | +1.94% | 6.39x | 3571 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 4 | CC/USD ⭐ | 0.08248 | 85.75 | +1.12% | 1.35x | 6396 | STRONG 98/100 | HIGH 60/100 | Watch |
| 5 | ADA/USD | 0.131125 | 83.78 | +0.35% | 3.70x | 7696 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 6 | HBAR/USD | 0.04783 | 81.92 | +0.27% | 1.29x | 4239 | STRONG 76/100 | HIGH 60/100 | Watch |
| 7 | LINK/USD ⭐ | 7.93709 | 77.83 | +0.11% | 1.45x | 6793 | STRONG 84/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LIGHTER/USD, ENA/USD, HYPE/USD, LINK/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
