# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T04:32:59.523499+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47749642870
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 670f08216a896bb071cdd9d7b192a0cf5c5da21b (atomic ledger/results publication)
**Ledger generation:** 3341 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1473.86 | 78.121 | 74.997 | +3.02% | +0.36% | 1.13x | 2.2 | 2026-12-07T04:32:53.692887+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 2 | LTC/USD | 35.06 | 76.388 | 59.817 | +1.10% | +0.31% | 3.84x | 5.7 | 2026-12-07T04:32:53.692887+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XRP/USD | 0.77991 | 71.022 | 63.785 | +1.39% | +0.29% | 1.58x | 1.9 | 2026-12-07T04:32:53.692887+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XBT/USD | 47393 | 69.985 | 70.189 | +2.17% | +0.36% | 0.80x | 0.0 | 2026-12-07T04:32:53.692887+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 5 | TRX/USD | 0.264804 | 69.439 | 53.102 | +0.38% | +0.27% | 3.44x | 1.7 | 2026-12-07T04:32:53.692887+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0496911 | 67.797 | 63.367 | +1.42% | +0.65% | 1.12x | 3.1 | 2026-12-07T04:32:53.692887+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 7 | LINK/USD | 7.63677 | 66.033 | 59.495 | +1.22% | +0.33% | 1.49x | 8.0 | 2026-12-07T04:32:53.692887+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XMR/USD | 304 | 63.621 | 64.758 | +1.93% | -0.48% | 1.13x | 7.6 | 2026-12-07T04:32:53.692887+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XLM/USD | 0.120152 | 63.181 | 55.927 | +0.41% | +0.42% | 1.51x | 3.9 | 2026-12-07T04:32:53.692887+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5928 | 60.060 | 60.711 | +1.06% | +0.41% | 0.73x | 3.4 | 2026-12-07T04:32:53.692887+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | QNT/USD | 121.73 | 58.154 | 58.504 | +1.42% | +0.22% | 0.85x | 6.6 | 2026-12-07T04:32:53.692887+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 12 | PEPE/USD | 3.535e-06 | 55.400 | 57.356 | +0.74% | +0.54% | 0.53x | 5.7 | 2026-12-07T04:32:53.692887+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 74.997 | 1473.86 | +0.36% | 1.13x |
| 2 | XBT/USD | 70.189 | 47393 | +0.36% | 0.80x |
| 3 | XMR/USD | 64.758 | 304 | -0.48% | 1.13x |
| 4 | XRP/USD | 63.785 | 0.77991 | +0.29% | 1.58x |
| 5 | XDG/USD | 63.367 | 0.0496911 | +0.65% | 1.12x |
| 6 | SUI/USD | 60.711 | 0.5928 | +0.41% | 0.73x |
| 7 | LTC/USD | 59.817 | 35.06 | +0.31% | 3.84x |
| 8 | LINK/USD | 59.495 | 7.63677 | +0.33% | 1.49x |
| 9 | QNT/USD | 58.504 | 121.73 | +0.22% | 0.85x |
| 10 | PEPE/USD | 57.356 | 3.535e-06 | +0.54% | 0.53x |
| 11 | XLM/USD | 55.927 | 0.120152 | +0.42% | 1.51x |
| 12 | TRX/USD | 53.102 | 0.264804 | +0.27% | 3.44x |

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

- Persisted scans: 3341; predictions: 31016; observations: 2026392.
- Matured sampled outcomes across 1/6/24/48h: 87618; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47749642870 · **Generation:** 3341 · **Legacy run:** 47749642870
**Main quote time:** 2026-12-07T04:32:59.523499+00:00 · **Legacy report time:** 2026-12-07T04:33:39.341470+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1473.86 | 78.12 | +0.36% | 1.13x | STRONG 84/100 | HIGH 62/100 | Watch |
| 2 | LTC/USD ⭐ | 35.06 | 76.39 | +0.31% | 3.84x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.77991 | 71.02 | +0.29% | 1.58x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 4 | XBT/USD | 47393 | 69.98 | +0.36% | 0.80x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 5 | TRX/USD | 0.264804 | 69.44 | +0.27% | 3.44x | STRONG 90/100 | HIGH 55/100 | Watch |
| 6 | XDG/USD ⭐ | 0.0496911 | 67.80 | +0.65% | 1.12x | STRONG 79/100 | HIGH 62/100 | Watch |
| 7 | LINK/USD ⭐ | 7.63677 | 66.03 | +0.33% | 1.49x | STRONG 88/100 | HIGH 55/100 | Watch |
| 8 | XMR/USD | 304 | 63.62 | -0.48% | 1.13x | WEAK 42/100 | HIGH 68/100 | Watch |
| 9 | XLM/USD | 0.120152 | 63.18 | +0.42% | 1.51x | STRONG 77/100 | HIGH 55/100 | Watch |
| 10 | SUI/USD | 0.5928 | 60.06 | +0.41% | 0.73x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 11 | QNT/USD | 121.73 | 58.15 | +0.22% | 0.85x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 12 | PEPE/USD | 3.535e-06 | 55.40 | +0.54% | 0.53x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1475.03 | 87.26 | +0.36% | 1.13x | 55221 | STRONG 89/100 | HIGH 62/100 | Watch |
| 2 | XDG/USD ⭐ | 0.0497514 | 70.72 | +0.65% | 1.12x | 15270 | STRONG 80/100 | HIGH 62/100 | Watch |
| 3 | XRP/USD ⭐ | 0.7806 | 70.67 | +0.29% | 1.58x | 44863 | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 4 | LTC/USD ⭐ | 35.09 | 69.43 | +0.31% | 3.84x | 21530 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | LINK/USD ⭐ | 7.64613 | 58.87 | +0.33% | 1.49x | 13058 | STRONG 84/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD, LTC/USD, XRP/USD, XDG/USD, LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
