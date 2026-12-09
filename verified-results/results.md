# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T10:39:23.038838+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48282538257
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f76385dce4cc965705bce4791c7d8197327a0f44 (atomic ledger/results publication)
**Ledger generation:** 3533 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 48775.8 | 94.696 | 76.925 | +3.13% | +0.55% | 6.65x | 0.0 | 2026-12-09T10:39:16.565919+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 60.76 | 85.183 | 71.170 | +2.43% | -0.20% | 2.98x | 1.6 | 2026-12-09T10:39:16.565919+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XRP/USD | 0.80241 | 84.344 | 67.090 | +1.76% | +0.45% | 6.82x | 0.5 | 2026-12-09T10:39:16.565919+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SOL/USD | 60.56 | 81.151 | 64.496 | +1.47% | +0.33% | 6.37x | 1.7 | 2026-12-09T10:39:16.565919+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | LTC/USD | 35.47 | 80.490 | 62.797 | +1.52% | +0.54% | 3.21x | 5.6 | 2026-12-09T10:39:16.565919+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XMR/USD | 354.52 | 76.552 | 65.728 | +2.22% | +0.34% | 1.91x | 9.6 | 2026-12-09T10:39:16.565919+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | LINK/USD | 7.3326 | 71.607 | 58.922 | +0.92% | +0.47% | 2.03x | 5.0 | 2026-12-09T10:39:16.565919+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | USELESS/USD | 0.08595 | 71.327 | 70.085 | +8.50% | +0.45% | 0.90x | 22.2 | 2026-12-09T10:39:16.565919+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 9 | ETH/USD | 1448.87 | 70.920 | 65.007 | +1.43% | +0.48% | 1.35x | 0.1 | 2026-12-09T10:39:16.565919+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 10 | APE/USD | 0.04225 | 63.612 | 60.872 | +4.92% | -0.14% | 1.34x | 11.8 | 2026-12-09T10:39:16.565919+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 11 | TAO/USD | 149.7925 | 63.398 | 47.577 | +0.27% | +0.16% | 5.43x | 6.6 | 2026-12-09T10:39:16.565919+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0488962 | 61.056 | 54.104 | +0.77% | +0.49% | 1.45x | 0.3 | 2026-12-09T10:39:16.565919+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 76.925 | 48775.8 | +0.55% | 6.65x |
| 2 | HYPE/USD | 71.170 | 60.76 | -0.20% | 2.98x |
| 3 | USELESS/USD | 70.085 | 0.08595 | +0.45% | 0.90x |
| 4 | XRP/USD | 67.090 | 0.80241 | +0.45% | 6.82x |
| 5 | XMR/USD | 65.728 | 354.52 | +0.34% | 1.91x |
| 6 | ETH/USD | 65.007 | 1448.87 | +0.48% | 1.35x |
| 7 | SOL/USD | 64.496 | 60.56 | +0.33% | 6.37x |
| 8 | LTC/USD | 62.797 | 35.47 | +0.54% | 3.21x |
| 9 | APE/USD | 60.872 | 0.04225 | -0.14% | 1.34x |
| 10 | LINK/USD | 58.922 | 7.3326 | +0.47% | 2.03x |
| 11 | XDG/USD | 54.104 | 0.0488962 | +0.49% | 1.45x |
| 12 | TAO/USD | 47.577 | 149.7925 | +0.16% | 5.43x |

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

- Persisted scans: 3533; predictions: 33124; observations: 2141347.
- Matured sampled outcomes across 1/6/24/48h: 93346; gap abstentions: 35869. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 633 (sampled only; not a success-rate estimate).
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

**Writer:** 48282538257 · **Generation:** 3533 · **Legacy run:** 48282538257
**Main quote time:** 2026-12-09T10:39:23.038838+00:00 · **Legacy report time:** 2026-12-09T10:40:00.326570+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 48775.8 | 94.70 | +0.55% | 6.65x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD | 60.76 | 85.18 | -0.20% | 2.98x | STRONG 73/100 | HIGH 61/100 | Watch |
| 3 | XRP/USD ⭐ | 0.80241 | 84.34 | +0.45% | 6.82x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 60.56 | 81.15 | +0.33% | 6.37x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | LTC/USD | 35.47 | 80.49 | +0.54% | 3.21x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 6 | XMR/USD ⭐ | 354.52 | 76.55 | +0.34% | 1.91x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 7 | LINK/USD | 7.3326 | 71.61 | +0.47% | 2.03x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 8 | USELESS/USD | 0.08595 | 71.33 | +0.45% | 0.90x | MODERATE 56/100 | VERY_HIGH 79/100 | Watch |
| 9 | ETH/USD ⭐ | 1448.87 | 70.92 | +0.48% | 1.35x | STRONG 90/100 | HIGH 55/100 | Watch |
| 10 | APE/USD | 0.04225 | 63.61 | -0.14% | 1.34x | MODERATE 47/100 | VERY_HIGH 72/100 | Watch |
| 11 | TAO/USD | 149.7925 | 63.40 | +0.16% | 5.43x | STRONG 77/100 | HIGH 55/100 | Watch |
| 12 | XDG/USD | 0.0488962 | 61.06 | +0.49% | 1.45x | STRONG 76/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 48734.9 | 98.11 | +0.55% | 6.65x | 138036 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.80162 | 79.56 | +0.45% | 6.82x | 28386 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 60.52 | 74.58 | +0.33% | 6.37x | 40822 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XMR/USD ⭐ | 354.52 | 68.28 | +0.34% | 1.91x | 9034 | STRONG 84/100 | HIGH 61/100 | Consider small entry |
| 5 | ETH/USD ⭐ | 1447.69 | 67.47 | +0.48% | 1.35x | 46882 | STRONG 89/100 | HIGH 55/100 | Watch |
| 6 | ONDO/USD | 0.23109 | 62.92 | +0.09% | 1.49x | 4486 | MODERATE 66/100 | HIGH 60/100 | Watch |
| 7 | SENT/USD | 0.024244 | 61.76 | +0.45% | 1.69x | 3054 | STRONG 76/100 | HIGH 67/100 | Watch |

**Same-run overlap:** XBT/USD, XRP/USD, SOL/USD, XMR/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
