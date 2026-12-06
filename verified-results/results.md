# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T06:36:02.100015+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47618595891
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** b9c968fc62953a3aaede558f0d8efbe5a64653ac (atomic ledger/results publication)
**Ledger generation:** 3208 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1390.39 | 95.691 | 87.264 | +4.71% | +0.43% | 1.63x | 1.4 | 2026-12-06T06:35:54.332989+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SOL/USD | 58.58 | 94.618 | 78.421 | +3.59% | +0.24% | 4.62x | 3.4 | 2026-12-06T06:35:54.332989+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XMR/USD | 259.62 | 88.937 | 82.639 | +4.88% | +0.49% | 1.39x | 13.1 | 2026-12-06T06:35:54.332989+00:00 | Not calibrated | STRONG 84/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0455189 | 86.101 | 70.539 | +2.31% | +0.46% | 2.33x | 1.3 | 2026-12-06T06:35:54.332989+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | BNB/USD | 436.93 | 85.498 | 69.559 | +2.87% | +0.19% | 3.53x | 2.7 | 2026-12-06T06:35:54.332989+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XBT/USD | 43831.2 | 83.076 | 68.059 | +1.87% | +0.28% | 2.36x | 0.0 | 2026-12-06T06:35:54.332989+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | PEAQ/USD | 0.02034 | 80.890 | 68.580 | +7.79% | -0.54% | 3.86x | 14.7 | 2026-12-06T06:35:54.332989+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 8 | UNI/USD | 3.7956 | 79.340 | 62.123 | +1.36% | +0.44% | 22.27x | 4.7 | 2026-12-06T06:35:54.332989+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | XRP/USD | 0.74066 | 75.189 | 57.522 | +0.49% | +0.53% | 3.66x | 1.8 | 2026-12-06T06:35:54.332989+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | SUI/USD | 0.5632 | 73.552 | 55.969 | +0.39% | +0.52% | 3.69x | 3.6 | 2026-12-06T06:35:54.332989+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | AVAX/USD | 5.412 | 68.529 | 57.927 | +1.22% | +0.70% | 1.71x | 3.7 | 2026-12-06T06:35:54.332989+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 12 | BCH/USD | 163.77 | 67.800 | 67.728 | +3.74% | +0.37% | 0.82x | 6.7 | 2026-12-06T06:35:54.332989+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 87.264 | 1390.39 | +0.43% | 1.63x |
| 2 | XMR/USD | 82.639 | 259.62 | +0.49% | 1.39x |
| 3 | SOL/USD | 78.421 | 58.58 | +0.24% | 4.62x |
| 4 | XDG/USD | 70.539 | 0.0455189 | +0.46% | 2.33x |
| 5 | BNB/USD | 69.559 | 436.93 | +0.19% | 3.53x |
| 6 | PEAQ/USD | 68.580 | 0.02034 | -0.54% | 3.86x |
| 7 | XBT/USD | 68.059 | 43831.2 | +0.28% | 2.36x |
| 8 | BCH/USD | 67.728 | 163.77 | +0.37% | 0.82x |
| 9 | UNI/USD | 62.123 | 3.7956 | +0.44% | 22.27x |
| 10 | AVAX/USD | 57.927 | 5.412 | +0.70% | 1.71x |
| 11 | XRP/USD | 57.522 | 0.74066 | +0.53% | 3.66x |
| 12 | SUI/USD | 55.969 | 0.5632 | +0.52% | 3.69x |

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

- Persisted scans: 3208; predictions: 29457; observations: 1945602.
- Matured sampled outcomes across 1/6/24/48h: 82513; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 492 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47618595891 · **Generation:** 3208 · **Legacy run:** 47618595891
**Main quote time:** 2026-12-06T06:36:02.100015+00:00 · **Legacy report time:** 2026-12-06T06:36:26.028292+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1390.39 | 95.69 | +0.43% | 1.63x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 58.58 | 94.62 | +0.24% | 4.62x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XMR/USD ⭐ | 259.62 | 88.94 | +0.49% | 1.39x | STRONG 94/100 | HIGH 61/100 | Watch |
| 4 | XDG/USD ⭐ | 0.0455189 | 86.10 | +0.46% | 2.33x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | BNB/USD ⭐ | 436.93 | 85.50 | +0.19% | 3.53x | STRONG 98/100 | HIGH 55/100 | Watch |
| 6 | XBT/USD ⭐ | 43831.2 | 83.08 | +0.28% | 2.36x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | PEAQ/USD | 0.02034 | 80.89 | -0.54% | 3.86x | MODERATE 65/100 | VERY_HIGH 79/100 | Watch |
| 8 | UNI/USD | 3.7956 | 79.34 | +0.44% | 22.27x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 9 | XRP/USD | 0.74066 | 75.19 | +0.53% | 3.66x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 10 | SUI/USD | 0.5632 | 73.55 | +0.52% | 3.69x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 11 | AVAX/USD | 5.412 | 68.53 | +0.70% | 1.71x | STRONG 79/100 | HIGH 55/100 | Watch |
| 12 | BCH/USD | 163.77 | 67.80 | +0.37% | 0.82x | MODERATE 64/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1390.7 | 100.00 | +0.43% | 1.63x | 101359 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 58.6 | 100.00 | +0.24% | 4.62x | 77800 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XMR/USD ⭐ | 259.94 | 88.01 | +0.49% | 1.39x | 14404 | STRONG 94/100 | HIGH 61/100 | Watch |
| 4 | BNB/USD ⭐ | 436.93 | 87.90 | +0.19% | 3.53x | 14539 | STRONG 99/100 | HIGH 55/100 | Watch |
| 5 | XBT/USD ⭐ | 43826.1 | 80.51 | +0.28% | 2.36x | 307686 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XDG/USD ⭐ | 0.0455442 | 79.15 | +0.46% | 2.33x | 25790 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ETH/USD, SOL/USD, XMR/USD, XDG/USD, BNB/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
