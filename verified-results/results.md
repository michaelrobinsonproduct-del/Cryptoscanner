# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T02:27:55.243557+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47735397981
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** e322f15ab0ee78a386eea305426b384921f2dd71 (atomic ledger/results publication)
**Ledger generation:** 3328 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 304 | 83.092 | 59.646 | +1.93% | +1.69% | 3.59x | 17.8 | 2026-12-07T02:27:46.968801+00:00 | Not calibrated | STRONG 92/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1455.84 | 82.589 | 66.269 | +1.76% | +0.26% | 10.44x | 2.1 | 2026-12-07T02:27:46.968801+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | LTC/USD | 35.29 | 81.775 | 65.894 | +1.76% | +0.23% | 2.47x | 2.8 | 2026-12-07T02:27:46.968801+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XRP/USD | 0.77933 | 80.657 | 63.512 | +1.32% | +0.43% | 8.01x | 1.4 | 2026-12-07T02:27:46.968801+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XBT/USD | 46931.5 | 78.873 | 63.224 | +1.18% | +0.13% | 7.42x | 0.0 | 2026-12-07T02:27:46.968801+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SOL/USD | 61.65 | 76.784 | 59.912 | +0.82% | +0.37% | 7.13x | 1.6 | 2026-12-07T02:27:46.968801+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | PEPE/USD | 3.558e-06 | 76.149 | 61.962 | +1.40% | +0.22% | 2.31x | 5.6 | 2026-12-07T02:27:46.968801+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | XDG/USD | 0.0494154 | 75.903 | 60.736 | +0.85% | +0.03% | 8.02x | 0.5 | 2026-12-07T02:27:46.968801+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5909 | 75.156 | 58.437 | +0.73% | +0.46% | 2.44x | 3.4 | 2026-12-07T02:27:46.968801+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | LINK/USD | 7.62 | 74.393 | 58.251 | +0.99% | +0.23% | 4.19x | 7.4 | 2026-12-07T02:27:46.968801+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | UNI/USD | 4.0527 | 71.103 | 53.929 | +1.20% | +0.43% | 3.01x | 5.4 | 2026-12-07T02:27:46.968801+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | BCH/USD | 183.05 | 68.717 | 51.992 | +1.47% | +0.35% | 23.34x | 4.4 | 2026-12-07T02:27:46.968801+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 66.269 | 1455.84 | +0.26% | 10.44x |
| 2 | LTC/USD | 65.894 | 35.29 | +0.23% | 2.47x |
| 3 | XRP/USD | 63.512 | 0.77933 | +0.43% | 8.01x |
| 4 | XBT/USD | 63.224 | 46931.5 | +0.13% | 7.42x |
| 5 | PEPE/USD | 61.962 | 3.558e-06 | +0.22% | 2.31x |
| 6 | XDG/USD | 60.736 | 0.0494154 | +0.03% | 8.02x |
| 7 | SOL/USD | 59.912 | 61.65 | +0.37% | 7.13x |
| 8 | XMR/USD | 59.646 | 304 | +1.69% | 3.59x |
| 9 | SUI/USD | 58.437 | 0.5909 | +0.46% | 2.44x |
| 10 | LINK/USD | 58.251 | 7.62 | +0.23% | 4.19x |
| 11 | UNI/USD | 53.929 | 4.0527 | +0.43% | 3.01x |
| 12 | BCH/USD | 51.992 | 183.05 | +0.35% | 23.34x |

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

- Persisted scans: 3328; predictions: 30860; observations: 2018488.
- Matured sampled outcomes across 1/6/24/48h: 87134; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 601 (sampled only; not a success-rate estimate).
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

**Writer:** 47735397981 · **Generation:** 3328 · **Legacy run:** 47735397981
**Main quote time:** 2026-12-07T02:27:55.243557+00:00 · **Legacy report time:** 2026-12-07T02:28:30.764394+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 304 | 83.09 | +1.69% | 3.59x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1455.84 | 82.59 | +0.26% | 10.44x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | LTC/USD ⭐ | 35.29 | 81.77 | +0.23% | 2.47x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.77933 | 80.66 | +0.43% | 8.01x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD ⭐ | 46931.5 | 78.87 | +0.13% | 7.42x | STRONG 94/100 | HIGH 55/100 | Watch |
| 6 | SOL/USD ⭐ | 61.65 | 76.78 | +0.37% | 7.13x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | PEPE/USD ⭐ | 3.558e-06 | 76.15 | +0.22% | 2.31x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | XDG/USD | 0.0494154 | 75.90 | +0.03% | 8.02x | STRONG 83/100 | HIGH 55/100 | Watch |
| 9 | SUI/USD ⭐ | 0.5909 | 75.16 | +0.46% | 2.44x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 10 | LINK/USD | 7.62 | 74.39 | +0.23% | 4.19x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 11 | UNI/USD | 4.0527 | 71.10 | +0.43% | 3.01x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 12 | BCH/USD | 183.05 | 68.72 | +0.35% | 23.34x | STRONG 89/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1454.6 | 80.70 | +0.26% | 10.44x | 59253 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XMR/USD ⭐ | 304.52 | 75.38 | +1.69% | 3.59x | 13572 | STRONG 98/100 | HIGH 61/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 46928 | 74.37 | +0.13% | 7.42x | 193473 | STRONG 92/100 | HIGH 55/100 | Watch |
| 4 | XRP/USD ⭐ | 0.77872 | 74.34 | +0.43% | 8.01x | 45739 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XPL/USD | 0.02419 | 72.71 | +0.16% | 9.50x | 6157 | STRONG 76/100 | HIGH 66/100 | Watch |
| 6 | PEPE/USD ⭐ | 3.56e-06 | 69.72 | +0.22% | 2.31x | 10716 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | LTC/USD ⭐ | 35.31 | 69.04 | +0.23% | 2.47x | 20939 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | SOL/USD ⭐ | 61.64 | 67.49 | +0.37% | 7.13x | 54631 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 9 | SUI/USD ⭐ | 0.5909 | 61.17 | +0.46% | 2.44x | 11488 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 10 | HBAR/USD | 0.05044 | 60.24 | +0.70% | 1.15x | 16747 | MODERATE 65/100 | HIGH 62/100 | Watch |
| 11 | NIGHT/USD | 0.04587 | 56.45 | +0.61% | 1.18x | 23259 | MODERATE 63/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XMR/USD, ETH/USD, LTC/USD, XRP/USD, XBT/USD, SOL/USD, PEPE/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
