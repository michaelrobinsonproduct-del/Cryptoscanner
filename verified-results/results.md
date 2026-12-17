# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T11:16:58.668277+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50038062504
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b38ab5ab2ef0be5f49ca645451b21312171ef066 (atomic ledger/results publication)
**Ledger generation:** 4486 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LINK/USD | 7.47002 | 111.275 | 97.817 | +7.39% | +0.33% | 2.18x | 4.4 | 2026-12-17T11:16:51.135441+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ADA/USD | 0.127598 | 111.060 | 94.177 | +5.93% | +0.38% | 2.81x | 4.7 | 2026-12-17T11:16:51.135441+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | TAO/USD | 162.8064 | 110.740 | 97.634 | +7.66% | +0.85% | 1.89x | 4.7 | 2026-12-17T11:16:51.135441+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SUI/USD | 0.5628 | 104.953 | 99.111 | +6.81% | +0.75% | 1.21x | 1.8 | 2026-12-17T11:16:51.135441+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XLM/USD | 0.118792 | 102.849 | 87.769 | +4.74% | +0.02% | 3.33x | 0.8 | 2026-12-17T11:16:51.135441+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XRP/USD | 0.76394 | 97.165 | 84.685 | +4.26% | +0.31% | 2.09x | 0.3 | 2026-12-17T11:16:51.135441+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | ENA/USD | 0.1116 | 96.385 | 87.446 | +9.09% | +0.27% | 1.76x | 18.0 | 2026-12-17T11:16:51.135441+00:00 | Not calibrated | STRONG 88/100 | HIGH 61/100 | Consider small entry | WATCH |
| 8 | ETH/USD | 1433.42 | 95.354 | 93.401 | +5.49% | +0.88% | 0.76x | 0.1 | 2026-12-17T11:16:51.135441+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 9 | HYPE/USD | 66.21 | 91.754 | 83.660 | +4.20% | +0.15% | 1.73x | 1.5 | 2026-12-17T11:16:51.135441+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 10 | GEN/USD | 0.02977 | 91.210 | 89.617 | +6.89% | +1.19% | 0.56x | 6.7 | 2026-12-17T11:16:51.135441+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | VVV/USD | 26.463 | 90.925 | 88.544 | +7.03% | -0.30% | 1.39x | 14.4 | 2026-12-17T11:16:51.135441+00:00 | Not calibrated | MODERATE 60/100 | HIGH 67/100 | Watch | WATCH |
| 12 | SOL/USD | 56.92 | 85.203 | 89.929 | +5.12% | +0.23% | 0.41x | 1.8 | 2026-12-17T11:16:51.135441+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SUI/USD | 99.111 | 0.5628 | +0.75% | 1.21x |
| 2 | LINK/USD | 97.817 | 7.47002 | +0.33% | 2.18x |
| 3 | TAO/USD | 97.634 | 162.8064 | +0.85% | 1.89x |
| 4 | ADA/USD | 94.177 | 0.127598 | +0.38% | 2.81x |
| 5 | ETH/USD | 93.401 | 1433.42 | +0.88% | 0.76x |
| 6 | SOL/USD | 89.929 | 56.92 | +0.23% | 0.41x |
| 7 | GEN/USD | 89.617 | 0.02977 | +1.19% | 0.56x |
| 8 | VVV/USD | 88.544 | 26.463 | -0.30% | 1.39x |
| 9 | XLM/USD | 87.769 | 0.118792 | +0.02% | 3.33x |
| 10 | ENA/USD | 87.446 | 0.1116 | +0.27% | 1.76x |
| 11 | XRP/USD | 84.685 | 0.76394 | +0.31% | 2.09x |
| 12 | HYPE/USD | 83.660 | 66.21 | +0.15% | 1.73x |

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

- Persisted scans: 4486; predictions: 43704; observations: 2711750.
- Matured sampled outcomes across 1/6/24/48h: 128967; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 983 (sampled only; not a success-rate estimate).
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

**Writer:** 50038062504 · **Generation:** 4486 · **Legacy run:** 50038062504
**Main quote time:** 2026-12-17T11:16:58.668277+00:00 · **Legacy report time:** 2026-12-17T11:17:34.542089+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD ⭐ | 7.47002 | 111.28 | +0.33% | 2.18x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ADA/USD ⭐ | 0.127598 | 111.06 | +0.38% | 2.81x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | TAO/USD ⭐ | 162.8064 | 110.74 | +0.85% | 1.89x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SUI/USD ⭐ | 0.5628 | 104.95 | +0.75% | 1.21x | STRONG 95/100 | HIGH 62/100 | Watch |
| 5 | XLM/USD | 0.118792 | 102.85 | +0.02% | 3.33x | STRONG 95/100 | HIGH 55/100 | Watch |
| 6 | XRP/USD ⭐ | 0.76394 | 97.17 | +0.31% | 2.09x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | ENA/USD | 0.1116 | 96.39 | +0.27% | 1.76x | STRONG 88/100 | HIGH 61/100 | Consider small entry |
| 8 | ETH/USD | 1433.42 | 95.35 | +0.88% | 0.76x | STRONG 78/100 | HIGH 62/100 | Watch |
| 9 | HYPE/USD ⭐ | 66.21 | 91.75 | +0.15% | 1.73x | STRONG 91/100 | HIGH 55/100 | Watch |
| 10 | GEN/USD | 0.02977 | 91.21 | +1.19% | 0.56x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 11 | VVV/USD | 26.463 | 90.93 | -0.30% | 1.39x | MODERATE 60/100 | HIGH 67/100 | Watch |
| 12 | SOL/USD | 56.92 | 85.20 | +0.23% | 0.41x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03409 | 100.00 | +0.71% | 4.90x | 22560 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.76434 | 100.00 | +0.31% | 2.09x | 26614 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SUI/USD ⭐ | 0.5628 | 99.53 | +0.75% | 1.21x | 7935 | STRONG 95/100 | HIGH 62/100 | Watch |
| 4 | HYPE/USD ⭐ | 66.25 | 97.35 | +0.15% | 1.73x | 15662 | STRONG 94/100 | HIGH 55/100 | Watch |
| 5 | ADA/USD ⭐ | 0.127694 | 96.77 | +0.38% | 2.81x | 9112 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | LINK/USD ⭐ | 7.47039 | 95.54 | +0.33% | 2.18x | 8837 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | TAO/USD ⭐ | 162.845 | 93.95 | +0.85% | 1.89x | 8459 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** LINK/USD, ADA/USD, TAO/USD, SUI/USD, XRP/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
