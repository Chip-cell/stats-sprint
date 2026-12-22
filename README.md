# Stats Sprint

Interactive revision site for **Business Statistics for Entrepreneurs** (IIM Bangalore),
covering all four courses — BS1, BS2, BS3 and BS4.

123 lessons of condensed notes and **325 practice questions**, every one with worked
solutions. Each lesson opens with a plain-language explanation before any formula
appears, and every lesson carries at least one worked example.

## Business Statistics 1 — 86 questions

Papers of 1 February and 29 March 2026 (70 questions), plus 16 extra practice questions.

1. **Descriptive Statistics** — data types and scales, charts, centre, position, spread,
   z-scores and outliers
2. **Probability & Random Variables** — probability laws, two-way tables, Bayes, expectation
   and variance, linear combinations
3. **Discrete Probability Distributions** — portfolios, Bernoulli, Binomial, Poisson
4. **Continuous Distributions** — Uniform, Exponential, Normal, normal approximation

## Business Statistics 2 — 127 questions

The 24 May 2026 paper plus the September 2026 quiz bank.

1. **Distributions Related to Normal** — linear combinations, correlated combinations,
   inverse normal, chi-square, Student's t, F, reading the tables
2. **Sampling & Sampling Distributions** — sampling process and methods, point
   estimation, standard error, the Central Limit Theorem, sampling distribution of a
   proportion, distribution of the sample variance
3. **Confidence Intervals & Estimation** — estimator properties, sampling vs
   non-sampling error, intervals for a mean, proportion and variance, sample size
4. **Hypothesis Testing** — H0 and Ha, Type 1 and Type 2 errors, p-values, tests for
   mean, proportion and variance, covariance and correlation

## Business Statistics 3 — 82 questions

1. **ANOVA & Chi-squared Tests** — one-way ANOVA, sums of squares, the F-test, post-hoc
   analysis, goodness-of-fit for multinomial, binomial, normal and exponential data,
   covariance and correlation
2. **Simple Linear Regression** — the model, OLS, R², the t- and F-tests, residual
   diagnostics, outliers and influential observations
3. **Multiple Linear Regression 1** — partial coefficients, adjusted R², overall vs
   individual tests, multicollinearity, omitted variable bias
4. **Multiple Linear Regression 2** — dummy variables and the (k-1) rule, parallel
   regressions, interaction terms and moderation

## Business Statistics 4 — 30 questions

Advanced Statistics for Business (DS41x), with the December 2026 quiz.

1. **Non-Parametric Methods** — chi-square independence, goodness of fit, Wilcoxon, Mann-Whitney
2. **Advanced Regression Methods** — assumptions, logistic and curved models, variable selection
3. **Predictive Analysis** — accuracy metrics, seasonality, smoothing, AR models
4. **Statistics in Quality Management** — errors, decision theory, control charts, Six Sigma, DOE

## Features

- Formulas badged GIVEN / DERIVED / NOT GIVEN so you know what has to be memorised
- Worked solutions on every question; the interval-option papers also show an
  answer-band strip marking where the computed value falls
- **Mock exam** — 35 mixed questions on a 60-minute timer, with question palette,
  flagging and a graded review naming your weakest topics. Whole papers can also be
  sat individually
- **Exam planner** — set an exam date per subject and get a short list for today
- **Move my progress** — a copy-and-paste code carries progress to another device, no account
- **Redo my mistakes** — wrong answers from practice and mock exams are collected and come
  back until you get them right. Any single module can also be restarted
- **Exam history** — past mock scores are kept, and a running exam survives a refresh
- **Model-picker drill** — real question stems with the arithmetic stripped out
- **111 formula flashcards** — cards you mark are remembered and come first next time
- **Calculators** — binomial, Poisson (with rate conversion), normal, exponential,
  uniform, and descriptive statistics from pasted data
- **Reference tables** — full formula sheet, Z table, t and chi-square critical values
- Progress saved in the browser, light and dark themes, search across everything

## A note on one answer

Of the 90 questions taken from the three exam papers, 89 match the official keys. The
exception is May 2026 Q1, the chi-square p-value: the alternative hypothesis is
sigma-squared > 20, an upper-tail test, so the p-value is 0.4430 (`CHISQ.DIST.RT`).
The official key marks the 0.50-0.75 band, which is the left tail, 0.5570
(`CHISQ.DIST`). Both readings lead to the same decision — do not reject H0 — and the
question carries a flag in the app showing both.

## Notes pages

Every module also has a plain page under `notes/`, so the lessons can be read, linked and found by search
engines. After changing a lesson, run `python3 tools/build_pages.py` to rebuild them and `sitemap.xml`.

## Running it

One self-contained file. Open `index.html` in a browser, or serve the folder with any
static host. Live at https://chip-cell.github.io/stats-sprint/

## Solved examples

The pages in `guides/` are generated from `tools/guides.py`. After changing them run `python3 tools/build_pages.py`.
