# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T03:31:11.333560+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47603093001
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 79b8714b6339549e9d6a1409b1db1abe46198aaf (atomic ledger/results publication)
**Ledger generation:** 3194 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1402.06 | 113.959 | 91.745 | +5.59% | +1.44% | 4.91x | 4.7 | 2026-12-06T03:31:02.999008+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XMR/USD | 258.19 | 99.724 | 83.014 | +4.31% | +0.34% | 4.83x | 4.3 | 2026-12-06T03:31:02.999008+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XTEN/USD | 0.1027 | 96.619 | 71.604 | +6.87% | +10.67% | 1.00x | 9.6 | 2026-12-06T03:31:02.999008+00:00 | Not calibrated | STRONG 83/100 | VERY_HIGH 84/100 | Watch | WATCH |
| 4 | XBT/USD | 44464.7 | 95.876 | 76.712 | +3.34% | +0.83% | 3.43x | 3.3 | 2026-12-06T03:31:02.999008+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | LTC/USD | 33.27 | 93.299 | 74.353 | +3.19% | +0.79% | 4.17x | 6.0 | 2026-12-06T03:31:02.999008+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | SOL/USD | 59.54 | 92.504 | 90.331 | +5.29% | +0.59% | 0.92x | 3.4 | 2026-12-06T03:31:02.999008+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0457548 | 91.497 | 72.689 | +2.84% | +0.76% | 2.82x | 4.4 | 2026-12-06T03:31:02.999008+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | HYPE/USD | 61.47 | 90.669 | 86.030 | +4.67% | +0.89% | 1.02x | 3.3 | 2026-12-06T03:31:02.999008+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 9 | UNI/USD | 3.8498 | 90.507 | 71.119 | +2.80% | +0.88% | 8.30x | 7.0 | 2026-12-06T03:31:02.999008+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | TAO/USD | 148.727 | 90.489 | 71.473 | +3.19% | +0.98% | 2.41x | 11.7 | 2026-12-06T03:31:02.999008+00:00 | Not calibrated | STRONG 95/100 | HIGH 61/100 | Consider small entry | WATCH |
| 11 | BNB/USD | 442.63 | 90.308 | 80.402 | +4.21% | +0.95% | 1.51x | 2.3 | 2026-12-06T03:31:02.999008+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | XRP/USD | 0.74847 | 84.278 | 65.416 | +1.55% | +0.77% | 3.81x | 0.8 | 2026-12-06T03:31:02.999008+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 91.745 | 1402.06 | +1.44% | 4.91x |
| 2 | SOL/USD | 90.331 | 59.54 | +0.59% | 0.92x |
| 3 | HYPE/USD | 86.030 | 61.47 | +0.89% | 1.02x |
| 4 | XMR/USD | 83.014 | 258.19 | +0.34% | 4.83x |
| 5 | BNB/USD | 80.402 | 442.63 | +0.95% | 1.51x |
| 6 | XBT/USD | 76.712 | 44464.7 | +0.83% | 3.43x |
| 7 | LTC/USD | 74.353 | 33.27 | +0.79% | 4.17x |
| 8 | XDG/USD | 72.689 | 0.0457548 | +0.76% | 2.82x |
| 9 | XTEN/USD | 71.604 | 0.1027 | +10.67% | 1.00x |
| 10 | TAO/USD | 71.473 | 148.727 | +0.98% | 2.41x |
| 11 | UNI/USD | 71.119 | 3.8498 | +0.88% | 8.30x |
| 12 | XRP/USD | 65.416 | 0.74847 | +0.77% | 3.81x |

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

- Persisted scans: 3194; predictions: 29289; observations: 1937104.
- Matured sampled outcomes across 1/6/24/48h: 81869; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 470 (sampled only; not a success-rate estimate).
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

**Writer:** 47603093001 · **Generation:** 3194 · **Legacy run:** 47603093001
**Main quote time:** 2026-12-06T03:31:11.333560+00:00 · **Legacy report time:** 2026-12-06T03:31:39.237524+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1402.06 | 113.96 | +1.44% | 4.91x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XMR/USD ⭐ | 258.19 | 99.72 | +0.34% | 4.83x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XTEN/USD | 0.1027 | 96.62 | +10.67% | 1.00x | STRONG 83/100 | VERY_HIGH 84/100 | Watch |
| 4 | XBT/USD ⭐ | 44464.7 | 95.88 | +0.83% | 3.43x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | LTC/USD ⭐ | 33.27 | 93.30 | +0.79% | 4.17x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | SOL/USD | 59.54 | 92.50 | +0.59% | 0.92x | STRONG 76/100 | HIGH 62/100 | Watch |
| 7 | XDG/USD ⭐ | 0.0457548 | 91.50 | +0.76% | 2.82x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | HYPE/USD ⭐ | 61.47 | 90.67 | +0.89% | 1.02x | STRONG 90/100 | HIGH 62/100 | Watch |
| 9 | UNI/USD ⭐ | 3.8498 | 90.51 | +0.88% | 8.30x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 10 | TAO/USD ⭐ | 148.727 | 90.49 | +0.98% | 2.41x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 11 | BNB/USD ⭐ | 442.63 | 90.31 | +0.95% | 1.51x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 12 | XRP/USD | 0.74847 | 84.28 | +0.77% | 3.81x | STRONG 97/100 | HIGH 55/100 | Consider small entry |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1400.69 | 100.00 | +1.44% | 4.91x | 101114 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | BNB/USD ⭐ | 442.02 | 99.06 | +0.95% | 1.51x | 15172 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XMR/USD ⭐ | 258.65 | 94.03 | +0.34% | 4.83x | 15265 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | XDG/USD ⭐ | 0.0456947 | 93.18 | +0.76% | 2.82x | 26560 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | UNI/USD ⭐ | 3.8417 | 93.16 | +0.88% | 8.30x | 22095 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | HYPE/USD ⭐ | 61.46 | 92.97 | +0.89% | 1.02x | 54390 | STRONG 91/100 | HIGH 62/100 | Watch |
| 7 | XBT/USD ⭐ | 44390.5 | 90.58 | +0.83% | 3.43x | 322083 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | TAO/USD ⭐ | 148.3525 | 88.12 | +0.98% | 2.41x | 20194 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | DRV/USD | 0.34436 | 87.43 | +0.82% | 3.39x | 8035 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 10 | LTC/USD ⭐ | 33.22 | 86.78 | +0.79% | 4.17x | 22674 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 11 | BCH/USD | 163.47 | 83.83 | +0.89% | 8.97x | 7998 | STRONG 97/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ETH/USD, XMR/USD, XBT/USD, LTC/USD, XDG/USD, HYPE/USD, UNI/USD, TAO/USD, BNB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
