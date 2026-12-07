# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T00:22:17.850672+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47721631152
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 42309a7cf3fdd3ab6031d98cedda16f6657db6cc (atomic ledger/results publication)
**Ledger generation:** 3316 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HBAR/USD | 0.0507 | 85.663 | 63.547 | +1.64% | +1.42% | 3.35x | 5.9 | 2026-12-07T00:22:10.012766+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | QNT/USD | 120.74 | 72.774 | 54.985 | +0.60% | +0.56% | 47.45x | 5.8 | 2026-12-07T00:22:10.012766+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | PEPE/USD | 3.554e-06 | 72.209 | 62.571 | +1.28% | +0.74% | 1.59x | 2.8 | 2026-12-07T00:22:10.012766+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SUI/USD | 0.5894 | 69.806 | 56.644 | +0.48% | +0.49% | 2.07x | 3.4 | 2026-12-07T00:22:10.012766+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XDG/USD | 0.04926 | 68.472 | 57.287 | +0.54% | +0.20% | 2.02x | 2.9 | 2026-12-07T00:22:10.012766+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XRP/USD | 0.77411 | 67.098 | 59.210 | +0.64% | +0.77% | 1.40x | 0.5 | 2026-12-07T00:22:10.012766+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 7 | LTC/USD | 34.97 | 62.702 | 57.992 | +0.84% | +0.83% | 1.05x | 5.7 | 2026-12-07T00:22:10.012766+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XBT/USD | 46556.6 | 59.139 | 57.567 | +0.37% | +0.13% | 1.09x | 0.0 | 2026-12-07T00:22:10.012766+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XLM/USD | 0.120178 | 53.596 | 54.950 | +0.43% | -0.02% | 0.88x | 6.2 | 2026-12-07T00:22:10.012766+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | DOT/USD | 0.5243 | 52.151 | 36.252 | +0.46% | +0.38% | 2.40x | 3.8 | 2026-12-07T00:22:10.012766+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 11 | SOL/USD | 61.31 | 51.952 | 56.016 | +0.26% | +0.25% | 0.47x | 1.6 | 2026-12-07T00:22:10.012766+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | NEAR/USD | 2.899 | 50.766 | 56.559 | +0.67% | +0.63% | 0.10x | 6.2 | 2026-12-07T00:22:10.012766+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HBAR/USD | 63.547 | 0.0507 | +1.42% | 3.35x |
| 2 | PEPE/USD | 62.571 | 3.554e-06 | +0.74% | 1.59x |
| 3 | XRP/USD | 59.210 | 0.77411 | +0.77% | 1.40x |
| 4 | LTC/USD | 57.992 | 34.97 | +0.83% | 1.05x |
| 5 | XBT/USD | 57.567 | 46556.6 | +0.13% | 1.09x |
| 6 | XDG/USD | 57.287 | 0.04926 | +0.20% | 2.02x |
| 7 | SUI/USD | 56.644 | 0.5894 | +0.49% | 2.07x |
| 8 | NEAR/USD | 56.559 | 2.899 | +0.63% | 0.10x |
| 9 | SOL/USD | 56.016 | 61.31 | +0.25% | 0.47x |
| 10 | QNT/USD | 54.985 | 120.74 | +0.56% | 47.45x |
| 11 | XLM/USD | 54.950 | 0.120178 | -0.02% | 0.88x |
| 12 | DOT/USD | 36.252 | 0.5243 | +0.38% | 2.40x |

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

- Persisted scans: 3316; predictions: 30748; observations: 2011192.
- Matured sampled outcomes across 1/6/24/48h: 86643; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 591 (sampled only; not a success-rate estimate).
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

**Writer:** 47721631152 · **Generation:** 3316 · **Legacy run:** 47721631152
**Main quote time:** 2026-12-07T00:22:17.850672+00:00 · **Legacy report time:** 2026-12-07T00:22:49.426217+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HBAR/USD ⭐ | 0.0507 | 85.66 | +1.42% | 3.35x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | QNT/USD ⭐ | 120.74 | 72.77 | +0.56% | 47.45x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PEPE/USD ⭐ | 3.554e-06 | 72.21 | +0.74% | 1.59x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 4 | SUI/USD ⭐ | 0.5894 | 69.81 | +0.49% | 2.07x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XDG/USD ⭐ | 0.04926 | 68.47 | +0.20% | 2.02x | STRONG 89/100 | HIGH 55/100 | Watch |
| 6 | XRP/USD ⭐ | 0.77411 | 67.10 | +0.77% | 1.40x | STRONG 89/100 | HIGH 55/100 | Watch |
| 7 | LTC/USD ⭐ | 34.97 | 62.70 | +0.83% | 1.05x | STRONG 76/100 | HIGH 62/100 | Watch |
| 8 | XBT/USD ⭐ | 46556.6 | 59.14 | +0.13% | 1.09x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 9 | XLM/USD | 0.120178 | 53.60 | -0.02% | 0.88x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 10 | DOT/USD | 0.5243 | 52.15 | +0.38% | 2.40x | STRONG 81/100 | HIGH 60/100 | Watch |
| 11 | SOL/USD | 61.31 | 51.95 | +0.25% | 0.47x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 12 | NEAR/USD | 2.899 | 50.77 | +0.63% | 0.10x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HBAR/USD ⭐ | 0.05066 | 71.20 | +1.42% | 3.35x | 19978 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 3.562e-06 | 63.48 | +0.74% | 1.59x | 10817 | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.77435 | 61.63 | +0.77% | 1.40x | 45851 | STRONG 86/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD ⭐ | 46615.7 | 58.67 | +0.13% | 1.09x | 188811 | MODERATE 64/100 | HIGH 62/100 | Watch |
| 5 | XDG/USD ⭐ | 0.049243 | 57.48 | +0.20% | 2.02x | 16662 | STRONG 84/100 | HIGH 55/100 | Watch |
| 6 | SUI/USD ⭐ | 0.5893 | 56.50 | +0.49% | 2.07x | 11887 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 7 | QNT/USD ⭐ | 120.73 | 54.75 | +0.56% | 47.45x | 10750 | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 8 | LTC/USD ⭐ | 34.96 | 52.96 | +0.83% | 1.05x | 20136 | STRONG 71/100 | HIGH 62/100 | Watch |
| 9 | TAO/USD | 155.7812 | 50.52 | +0.27% | 2.17x | 10916 | STRONG 80/100 | HIGH 55/100 | Watch |
| 10 | NIGHT/USD | 0.04557 | 47.13 | +0.20% | 1.15x | 24434 | MODERATE 49/100 | HIGH 62/100 | Watch |

**Same-run overlap:** HBAR/USD, QNT/USD, PEPE/USD, SUI/USD, XDG/USD, XRP/USD, LTC/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
