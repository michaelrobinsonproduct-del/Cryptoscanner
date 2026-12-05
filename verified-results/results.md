# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T07:20:29.795211+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47493032695
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 819a2297eb9b4df30cb11716bd664405be6c0158 (atomic ledger/results publication)
**Ledger generation:** 3097 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.0896 | 109.083 | 87.296 | +5.41% | +1.36% | 2.54x | 11.2 | 2026-12-05T07:20:22.348020+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 22.858 | 94.999 | 91.399 | +5.73% | +1.07% | 0.82x | 7.4 | 2026-12-05T07:20:22.348020+00:00 | Not calibrated | STRONG 77/100 | HIGH 62/100 | Watch | WATCH |
| 3 | UNI/USD | 3.8429 | 94.469 | 74.087 | +3.34% | +1.08% | 2.53x | 8.6 | 2026-12-05T07:20:22.348020+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | CC/USD | 0.0694 | 93.629 | 83.874 | +7.51% | +0.78% | 1.58x | 7.2 | 2026-12-05T07:20:22.348020+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | TRUMP/USD | 0.7445 | 87.219 | 72.645 | +8.02% | +0.87% | 2.02x | 22.8 | 2026-12-05T07:20:22.348020+00:00 | Not calibrated | STRONG 89/100 | HIGH 67/100 | Consider small entry | WATCH |
| 6 | TAO/USD | 147.6316 | 84.517 | 74.686 | +3.03% | +0.65% | 1.66x | 3.1 | 2026-12-05T07:20:22.348020+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | NIGHT/USD | 0.04715 | 79.759 | 71.664 | +3.08% | +0.82% | 1.40x | 4.2 | 2026-12-05T07:20:22.348020+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 8 | HBAR/USD | 0.04528 | 79.060 | 73.932 | +2.86% | +0.38% | 1.32x | 2.2 | 2026-12-05T07:20:22.348020+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 9 | BNB/USD | 442.24 | 79.059 | 74.620 | +2.92% | +0.50% | 1.19x | 1.6 | 2026-12-05T07:20:22.348020+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XLM/USD | 0.106271 | 76.905 | 69.571 | +2.44% | +0.27% | 1.60x | 5.0 | 2026-12-05T07:20:22.348020+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | PUMP/USD | 0.002305 | 76.862 | 83.399 | +4.68% | +0.61% | 0.04x | 4.3 | 2026-12-05T07:20:22.348020+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | AAVE/USD | 77.78 | 73.566 | 57.764 | +0.80% | +0.69% | 2.24x | 5.1 | 2026-12-05T07:20:22.348020+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 91.399 | 22.858 | +1.07% | 0.82x |
| 2 | ENA/USD | 87.296 | 0.0896 | +1.36% | 2.54x |
| 3 | CC/USD | 83.874 | 0.0694 | +0.78% | 1.58x |
| 4 | PUMP/USD | 83.399 | 0.002305 | +0.61% | 0.04x |
| 5 | TAO/USD | 74.686 | 147.6316 | +0.65% | 1.66x |
| 6 | BNB/USD | 74.620 | 442.24 | +0.50% | 1.19x |
| 7 | UNI/USD | 74.087 | 3.8429 | +1.08% | 2.53x |
| 8 | HBAR/USD | 73.932 | 0.04528 | +0.38% | 1.32x |
| 9 | TRUMP/USD | 72.645 | 0.7445 | +0.87% | 2.02x |
| 10 | NIGHT/USD | 71.664 | 0.04715 | +0.82% | 1.40x |
| 11 | XLM/USD | 69.571 | 0.106271 | +0.27% | 1.60x |
| 12 | AAVE/USD | 57.764 | 77.78 | +0.69% | 2.24x |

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

- Persisted scans: 3097; predictions: 28163; observations: 1878225.
- Matured sampled outcomes across 1/6/24/48h: 77752; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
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

**Writer:** 47493032695 · **Generation:** 3097 · **Legacy run:** 47493032695
**Main quote time:** 2026-12-05T07:20:29.795211+00:00 · **Legacy report time:** 2026-12-05T07:21:04.291049+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.0896 | 109.08 | +1.36% | 2.54x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | VVV/USD | 22.858 | 95.00 | +1.07% | 0.82x | STRONG 77/100 | HIGH 62/100 | Watch |
| 3 | UNI/USD ⭐ | 3.8429 | 94.47 | +1.08% | 2.53x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | CC/USD ⭐ | 0.0694 | 93.63 | +0.78% | 1.58x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | TRUMP/USD | 0.7445 | 87.22 | +0.87% | 2.02x | STRONG 89/100 | HIGH 67/100 | Consider small entry |
| 6 | TAO/USD | 147.6316 | 84.52 | +0.65% | 1.66x | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 7 | NIGHT/USD ⭐ | 0.04715 | 79.76 | +0.82% | 1.40x | STRONG 95/100 | HIGH 55/100 | Watch |
| 8 | HBAR/USD ⭐ | 0.04528 | 79.06 | +0.38% | 1.32x | STRONG 95/100 | HIGH 55/100 | Watch |
| 9 | BNB/USD ⭐ | 442.24 | 79.06 | +0.50% | 1.19x | STRONG 85/100 | HIGH 62/100 | Watch |
| 10 | XLM/USD | 0.106271 | 76.91 | +0.27% | 1.60x | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 11 | PUMP/USD | 0.002305 | 76.86 | +0.61% | 0.04x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 12 | AAVE/USD | 77.78 | 73.57 | +0.69% | 2.24x | STRONG 92/100 | HIGH 55/100 | Consider small entry |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.0895 | 95.25 | +1.36% | 2.54x | 10496 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | UNI/USD ⭐ | 3.8417 | 88.52 | +1.08% | 2.53x | 27094 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | FIL/USD | 0.412 | 85.97 | +0.73% | 15.37x | 13796 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 4 | USELESS/USD | 0.072 | 85.53 | +2.13% | 1.79x | 6197 | STRONG 83/100 | HIGH 61/100 | Consider small entry |
| 5 | NIGHT/USD ⭐ | 0.04704 | 84.21 | +0.82% | 1.40x | 39795 | STRONG 97/100 | HIGH 55/100 | Watch |
| 6 | BNB/USD ⭐ | 442.2 | 82.82 | +0.50% | 1.19x | 19507 | STRONG 86/100 | HIGH 62/100 | Watch |
| 7 | CC/USD ⭐ | 0.06953 | 82.19 | +0.78% | 1.58x | 9064 | STRONG 91/100 | HIGH 61/100 | Consider small entry |
| 8 | TON/USD | 0.723 | 81.49 | +0.14% | 2.24x | 6954 | STRONG 76/100 | HIGH 67/100 | Watch |
| 9 | HBAR/USD ⭐ | 0.04526 | 79.38 | +0.38% | 1.32x | 28874 | STRONG 95/100 | HIGH 55/100 | Watch |
| 10 | OP/USD | 0.06429 | 77.40 | +0.53% | 1.06x | 5266 | STRONG 74/100 | HIGH 67/100 | Watch |

**Same-run overlap:** ENA/USD, UNI/USD, CC/USD, NIGHT/USD, HBAR/USD, BNB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
