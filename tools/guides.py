"""Solved-example guides. Each entry becomes guides/<slug>.html when tools/build_pages.py runs.
Every number here is an original example, checked against scipy."""

def table(head, rows, foot=None):
    h = ''.join(f'<th>{c}</th>' for c in head)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    f = ('<tr>' + ''.join(f'<td><b>{c}</b></td>' for c in foot) + '</tr>') if foot else ''
    return f'<div class="tw"><table><thead><tr>{h}</tr></thead><tbody>{b}{f}</tbody></table></div>'

def box(kind, head, body):
    return f'<div class="callout c-{kind}"><div class="c-head">{head}</div><div class="c-body">{body}</div></div>'

G = []
def guide(slug, title, h1, desc, lead, mod, sections):
    G.append(dict(slug=slug, title=title, h1=h1, desc=desc, lead=lead, mod=mod, sections=sections))

guide('which-statistical-test-to-use',
 'Which Statistical Test to Use? A Simple Table',
 'Which statistical test should you use?',
 'Pick the right test in three questions: what you are comparing, how many groups there are and whether the data is normal. With a table and examples.',
 'Three questions settle almost every case: what kind of data do you have, how many groups are you comparing, and are the same people measured twice?',
 8, [
 ('The quick table', '<p>Find the row that matches your question. The last column is the fallback when the data is ranked, or clearly not normal in a small sample.</p>' + table(
  ['You want to compare', 'Use', 'If not normal, or ranks'],
  [['One mean with a claimed value, σ known', 'z-test', 'Wilcoxon signed-rank'],
   ['One mean with a claimed value, σ unknown', 'One-sample t-test', 'Wilcoxon signed-rank'],
   ['Two separate groups', 'Two-sample t-test', 'Mann–Whitney U'],
   ['The same group before and after', 'Paired t-test', 'Wilcoxon signed-rank'],
   ['Three or more separate groups', 'One-way ANOVA', 'Kruskal–Wallis'],
   ['One proportion with a claimed value', 'z-test for a proportion', 'Exact binomial test'],
   ['Two categorical variables', 'Chi-square test of independence', '–'],
   ['Observed counts with an expected pattern', 'Chi-square goodness of fit', '–'],
   ['Two variances', 'F-test', 'Levene’s test'],
   ['How one number changes with another', 'Regression or correlation', 'Spearman rank correlation']])),
 ('Question 1: averages, counts or relationships?', '<ul><li><b>Averages</b> (marks, salaries, delivery times): t-tests and ANOVA.</li><li><b>Counts in categories</b> (how many said yes, which brand they chose): chi-square, or a z-test for one proportion.</li><li><b>Relationships between two numbers</b> (ad spend and sales): regression or correlation.</li></ul>'),
 ('Question 2: separate groups or the same group twice?', '<p>If each value in one column belongs with one value in the other, the data is <b>paired</b>. The same employee before and after training is paired. Two different branches are not.</p>' + box('trap', 'The common mistake', 'Running a two-sample t-test on before-and-after data. It treats differences between people as noise, so a real improvement can be missed. Take the differences first, then run a one-sample t-test on them.')),
 ('Question 3: z or t?', '<p>Use <b>z</b> when the population standard deviation σ is given. Use <b>t</b> when you only have the sample standard deviation s. With a large sample the two give almost the same answer.</p>'),
 ('Three examples', box('example', 'A company claims a mean delivery time of 30 minutes', 'You time 10 deliveries and calculate s yourself. One mean, σ unknown → <b>one-sample t-test</b>.') + box('example', 'Does the choice of plan depend on age group?', 'Both variables are categories and the data is counts → <b>chi-square test of independence</b>.') + box('example', 'Do three training methods give different average scores?', 'Three separate groups, one average each → <b>one-way ANOVA</b>. Three separate t-tests would push the chance of a false alarm to about 14%.')),
 ])

guide('one-way-anova-solved-example',
 'One-Way ANOVA Solved Example, Step by Step',
 'One-way ANOVA: a solved example',
 'A full one-way ANOVA worked by hand: group means, SSB, SSW, the ANOVA table, the F decision and which groups differ.',
 'A manager tries three store layouts for five days each and records daily sales in ₹ thousands. Do the layouts give different average sales? Test at the 5% level.',
 9, [
 ('The data', table(['Layout', 'Daily sales (₹ thousands)', 'Mean'], [['A', '23, 26, 21, 25, 25', '24'], ['B', '28, 31, 27, 30, 29', '29'], ['C', '22, 24, 20, 23, 21', '22']]) + '<p>There are k = 3 groups, n = 15 values, and the grand mean is 25.</p><p><b>H₀:</b> μ<sub>A</sub> = μ<sub>B</sub> = μ<sub>C</sub><br><b>H₁:</b> at least one mean is different</p>'),
 ('Step 1: variation between the groups (SSB)', '<p>How far is each group mean from the grand mean? Multiply each squared gap by the group size.</p><p>SSB = 5(24 − 25)² + 5(29 − 25)² + 5(22 − 25)² = 5 + 80 + 45 = <b>130</b></p>'),
 ('Step 2: variation within the groups (SSW)', '<p>How far is each value from its own group mean?</p><ul><li>A: 1 + 4 + 9 + 1 + 1 = 16</li><li>B: 1 + 4 + 4 + 1 + 0 = 10</li><li>C: 0 + 4 + 4 + 1 + 1 = 10</li></ul><p>SSW = 16 + 10 + 10 = <b>36</b></p>'),
 ('Step 3: the ANOVA table', table(['Source', 'SS', 'df', 'MS', 'F'], [['Between groups', '130', '2', '65', '21.67'], ['Within groups', '36', '12', '3', '']], ['Total', '166', '14', '', '']) + '<p>Each MS is SS divided by df, and F = 65 / 3 = 21.67.</p>'),
 ('Step 4: decide', '<p>The critical value F<sub>0.05</sub>(2, 12) is 3.89. Since 21.67 is larger, <b>reject H₀</b>. The p-value is about 0.0001. The layouts do not all give the same average sales.</p>' + box('trap', 'What ANOVA does not tell you', 'It says at least one mean differs. It does not say which one.')),
 ('Step 5: which layouts differ?', '<p>Tukey’s test uses q<sub>0.05</sub>(3, 12) = 3.77. The smallest gap that counts is 3.77 × √(3/5) = 2.92.</p>' + table(['Pair', 'Gap in means', 'Different?'], [['A and B', '5', 'Yes'], ['B and C', '7', 'Yes'], ['A and C', '2', 'No']]) + '<p>Layout B sells more than both others. A and C cannot be told apart.</p>'),
 ('When you can use it', '<ul><li>The groups are independent.</li><li>Each group is roughly normal.</li><li>The groups have similar variances.</li></ul><p>If the data is badly skewed or only ranked, use the <a href="mann-whitney-wilcoxon-kruskal-wallis-examples.html">Kruskal–Wallis test</a>.</p>'),
 ])

guide('chi-square-test-solved-examples',
 'Chi-Square Test Solved Examples: Independence and Goodness of Fit',
 'Chi-square test: two solved examples',
 'Chi-square test of independence and goodness of fit, worked by hand: expected counts, degrees of freedom, critical value and conclusion.',
 'Both tests compare the counts you saw with the counts you would expect if H₀ were true. What changes is where the expected counts come from.',
 9, [
 ('Example 1: does plan choice depend on age?', '<p>An app asks 300 users whether they chose the paid or the free plan.</p>' + table(['Age', 'Paid', 'Free', 'Total'], [['18–25', '60', '40', '100'], ['26–40', '45', '55', '100'], ['Over 40', '30', '70', '100']], ['Total', '135', '165', '300']) + '<p><b>H₀:</b> plan choice does not depend on age<br><b>H₁:</b> it does</p>'),
 ('Step 1: expected counts', '<p>Expected count = (row total × column total) / grand total.</p><p>For each age group: paid = 100 × 135 / 300 = <b>45</b>, and free = 100 × 165 / 300 = <b>55</b>.</p>'),
 ('Step 2: the test statistic', '<p>χ² = Σ (O − E)² / E</p>' + table(['Age', 'Paid', 'Free'], [['18–25', '(60 − 45)² / 45 = 5.00', '(40 − 55)² / 55 = 4.09'], ['26–40', '0', '0'], ['Over 40', '(30 − 45)² / 45 = 5.00', '(70 − 55)² / 55 = 4.09']]) + '<p>χ² = <b>18.18</b></p>'),
 ('Step 3: decide', '<p>df = (rows − 1)(columns − 1) = 2 × 1 = 2, so the 5% critical value is 5.991. Since 18.18 is larger, <b>reject H₀</b> (p ≈ 0.0001). Plan choice depends on age: younger users pick the paid plan more often.</p>' + box('trap', 'Dependence is not cause', 'The test shows the two variables are linked. It does not show that age causes the choice.')),
 ('Example 2: are orders spread evenly over the week?', '<p>A café gets 100 orders over five weekdays: 18, 22, 28, 17 and 15. Are orders equally likely every day?</p><p>If they are, each day should have 100 / 5 = 20 orders.</p><p>χ² = (4 + 4 + 64 + 9 + 25) / 20 = 106 / 20 = <b>5.30</b></p><p>df = 5 − 1 = 4, so the critical value is 9.488. Since 5.30 is smaller, <b>do not reject H₀</b> (p ≈ 0.26). The differences could easily be chance.</p>'),
 ('Before you use it', '<ul><li>Use counts, never percentages or averages.</li><li>Each person appears in one cell only.</li><li>Every expected count should be at least 5. If not, merge categories.</li><li>The test is always right-tailed.</li></ul>'),
 ])

guide('hypothesis-testing-solved-examples',
 'Hypothesis Testing Solved Examples: z, t and Proportion Tests',
 'Hypothesis testing: four solved examples',
 'Four hypothesis tests worked step by step: z-test, one-sample t-test, two-sample t-test and a test for a proportion, with p-values and conclusions.',
 'Every test follows the same five steps. Write the hypotheses, choose the test, calculate the statistic, compare it with the critical value, then answer in plain words.',
 8, [
 ('Example 1: z-test (σ known, two-tailed)', '<p>A machine should fill packets to 500 g, with σ = 12 g. A sample of 64 packets averages 503.2 g. Is the machine off target at the 5% level?</p><p><b>H₀:</b> μ = 500 &nbsp; <b>H₁:</b> μ ≠ 500</p><p>z = (503.2 − 500) / (12 / √64) = 3.2 / 1.5 = <b>2.13</b></p><p>The critical values are ±1.96. Since 2.13 is beyond 1.96, <b>reject H₀</b> (p ≈ 0.033). The machine is off target.</p>'),
 ('Example 2: one-sample t-test (σ unknown, right-tailed)', '<p>A restaurant claims that deliveries take 30 minutes or less on average. Ten deliveries take 31, 28, 35, 33, 30, 36, 29, 34, 32 and 32 minutes. Is the true average longer?</p><p><b>H₀:</b> μ ≤ 30 &nbsp; <b>H₁:</b> μ &gt; 30</p><p>x̄ = 32, and the squared deviations add up to 60, so s = √(60/9) = 2.582.</p><p>t = (32 − 30) / (2.582 / √10) = 2 / 0.8165 = <b>2.449</b></p><p>With df = 9 the critical value is 1.833. Since 2.449 is larger, <b>reject H₀</b> (p ≈ 0.018). Deliveries take longer than claimed.</p>'),
 ('Example 3: test for a proportion', '<p>A brand says more than 30% of shoppers know its name. In a survey, 132 of 400 do. Is the claim supported at the 5% level?</p><p><b>H₀:</b> p ≤ 0.30 &nbsp; <b>H₁:</b> p &gt; 0.30</p><p>p̂ = 132 / 400 = 0.33. The standard error uses the claimed value: √(0.3 × 0.7 / 400) = 0.0229.</p><p>z = 0.03 / 0.0229 = <b>1.31</b></p><p>The critical value is 1.645. Since 1.31 is smaller, <b>do not reject H₀</b> (p ≈ 0.095). The sample is above 30%, but not by enough to support the claim.</p>'),
 ('Example 4: two-sample t-test', '<p>Class 1 has 12 students, mean 78, s = 8. Class 2 has 15 students, mean 71, s = 9. Assume equal variances. Do the averages differ at the 5% level?</p><p><b>H₀:</b> μ₁ = μ₂ &nbsp; <b>H₁:</b> μ₁ ≠ μ₂</p><p>Pooled variance = (11 × 64 + 14 × 81) / 25 = 1838 / 25 = 73.52</p><p>Standard error = √(73.52 × (1/12 + 1/15)) = 3.321</p><p>t = 7 / 3.321 = <b>2.108</b></p><p>With df = 25 the critical values are ±2.060. Since 2.108 is beyond 2.060, <b>reject H₀</b> (p ≈ 0.045). The averages differ, though only just.</p>'),
 ('How to write the conclusion', box('tip', 'Say “do not reject”, not “accept”', 'A result that is not significant means the evidence was too weak. It does not prove H₀ is true.') + '<ul><li>If p is less than α, reject H₀.</li><li>If p is greater than α, do not reject H₀.</li></ul><p>Then answer the question that was asked, in ordinary words.</p>'),
 ])

guide('confidence-interval-solved-examples',
 'Confidence Interval Solved Examples: Mean, Proportion and Sample Size',
 'Confidence intervals: five solved examples',
 'Confidence intervals worked by hand for a mean (z and t), a proportion and a variance, plus how to find the sample size you need.',
 'Every interval for a mean or proportion has the same shape: estimate ± critical value × standard error. The work is choosing the right critical value.',
 7, [
 ('Example 1: mean, σ known (use z)', '<p>36 customers spend ₹82 on average, and σ = ₹15 is known. Find the 95% interval.</p><p>Margin = 1.96 × 15 / √36 = 1.96 × 2.5 = 4.9</p><p>Interval: 82 ± 4.9 = <b>₹77.10 to ₹86.90</b></p>'),
 ('Example 2: mean, σ unknown (use t)', '<p>16 batteries last 50 hours on average, with s = 6. Find the 95% interval.</p><p>With df = 15 the critical value is 2.131. Margin = 2.131 × 6 / √16 = 3.20</p><p>Interval: 50 ± 3.20 = <b>46.80 to 53.20 hours</b></p>'),
 ('Example 3: proportion', '<p>280 of 500 voters support a plan, so p̂ = 0.56. Find the 95% interval.</p><p>Standard error = √(0.56 × 0.44 / 500) = 0.0222. Margin = 1.96 × 0.0222 = 0.0435</p><p>Interval: <b>0.516 to 0.604</b>. The whole interval is above 0.50, so a majority is supported at this level.</p>'),
 ('Example 4: variance', '<p>A sample of 20 parts has s² = 25. Find the 95% interval for σ².</p><p>With df = 19 the chi-square values are 32.852 and 8.907.</p><p>Interval: (19 × 25) / 32.852 to (19 × 25) / 8.907 = <b>14.46 to 53.33</b></p>' + box('trap', 'It is not symmetric', 'The estimate 25 does not sit in the middle, because the chi-square curve is skewed. Never write a variance interval as ±.')),
 ('Example 5: how big a sample do you need?', '<p><b>For a mean:</b> you want a margin of 3 with σ = 15 at 95%.<br>n = (1.96 × 15 / 3)² = 96.04, so take <b>97</b>.</p><p><b>For a proportion:</b> you want a margin of 4 points and have no estimate, so use p = 0.5.<br>n = 0.25 × (1.96 / 0.04)² = 600.25, so take <b>601</b>.</p><p>Always round up. Rounding down misses the margin you asked for.</p>'),
 ('What 95% really means', '<p>If you repeated the sampling many times and built an interval each time, about 95% of those intervals would contain the true value. It does not mean there is a 95% chance that this one interval does: the true value is fixed, and this interval either contains it or does not.</p>'),
 ])

guide('binomial-vs-poisson-solved-examples',
 'Binomial vs Poisson Distribution: Difference and Solved Examples',
 'Binomial or Poisson? How to tell, with solved examples',
 'How to tell a binomial question from a Poisson one, with formulas, solved examples and when each can be approximated.',
 'Ask one question: is there a fixed number of tries? If yes, it is probably binomial. If you are counting events over time or space, it is probably Poisson.',
 3, [
 ('The difference', table(['', 'Binomial', 'Poisson'], [['What you count', 'Successes in n tries', 'Events in an interval'], ['Upper limit', 'n', 'None'], ['You are given', 'n and p', 'λ, the average count'], ['Mean', 'np', 'λ'], ['Variance', 'np(1 − p)', 'λ'], ['Typical wording', '“10 of 50 customers”', '“4 calls per hour”']])),
 ('Example 1: binomial', '<p>20% of visitors buy something. If 10 people visit, what is the chance that exactly 3 buy?</p><p>P(X = 3) = ¹⁰C₃ × 0.2³ × 0.8⁷ = 120 × 0.008 × 0.2097 = <b>0.201</b></p><p><b>At least 2 buy?</b> Subtract the cases you do not want:<br>P(0) = 0.8¹⁰ = 0.107 and P(1) = 10 × 0.2 × 0.8⁹ = 0.268<br>P(X ≥ 2) = 1 − 0.107 − 0.268 = <b>0.624</b></p>'),
 ('Example 2: Poisson', '<p>A help desk gets 4 calls an hour on average. What is the chance of exactly 2 calls in an hour?</p><p>P(X = 2) = e⁻⁴ × 4² / 2! = 0.0183 × 8 = <b>0.147</b></p><p><b>More than 2 calls?</b><br>P(0) + P(1) + P(2) = 0.018 + 0.073 + 0.147 = 0.238<br>P(X &gt; 2) = 1 − 0.238 = <b>0.762</b></p>' + box('trap', 'Match λ to the interval', 'If the question changes to half an hour, λ becomes 2. For three hours it becomes 12. Change λ before you use the formula.')),
 ('Using Poisson in place of binomial', '<p>When n is large and p is small, the two nearly match. Use λ = np.</p><p>A factory makes 500 bulbs, and 0.4% are faulty. What is the chance of exactly 2 faulty bulbs?</p><p>λ = 500 × 0.004 = 2, so P(X = 2) = e⁻² × 2² / 2! = <b>0.271</b>. The exact binomial answer is also 0.271.</p>'),
 ('Using normal in place of binomial', '<p>When np and n(1 − p) are both at least 5, use a normal curve with a 0.5 correction.</p><p>Toss a fair coin 100 times. What is the chance of 45 heads or fewer?</p><p>Mean = 50 and standard deviation = √25 = 5.<br>z = (45.5 − 50) / 5 = −0.90, so P ≈ <b>0.184</b>. The exact answer is also 0.184.</p>'),
 ])

guide('simple-linear-regression-solved-example',
 'Simple Linear Regression Solved Example, by Hand',
 'Simple linear regression: a solved example',
 'A full simple linear regression by hand: slope, intercept, R squared, standard error, the t-test for the slope and a prediction interval.',
 'A shop records its ad spend and its sales for six weeks. Find the line that predicts sales from ad spend, then check how good it is.',
 10, [
 ('The data', table(['Week', 'Ad spend x (₹ thousands)', 'Sales y (₹ thousands)'], [['1', '2', '25'], ['2', '3', '30'], ['3', '5', '38'], ['4', '6', '41'], ['5', '8', '52'], ['6', '9', '54']], ['Mean', '5.5', '40']) + '<p>From the data:</p><ul><li>Sₓₓ = Σ(x − x̄)² = 37.5</li><li>Sₓᵧ = Σ(x − x̄)(y − ȳ) = 158</li><li>Sᵧᵧ = Σ(y − ȳ)² = 670</li></ul>'),
 ('Step 1: the line', '<p>Slope b₁ = Sₓᵧ / Sₓₓ = 158 / 37.5 = <b>4.213</b></p><p>Intercept b₀ = ȳ − b₁x̄ = 40 − 4.213 × 5.5 = <b>16.827</b></p><p>ŷ = 16.827 + 4.213x</p><p>Each extra ₹1,000 of ads goes with about ₹4,213 more in sales.</p>'),
 ('Step 2: how well does it fit?', '<p>SSE = Sᵧᵧ − b₁Sₓᵧ = 670 − 665.707 = 4.293</p><p>R² = 1 − SSE / Sᵧᵧ = 1 − 4.293 / 670 = <b>0.994</b></p><p>The line explains 99.4% of the variation in sales. Real data rarely fits this well.</p>'),
 ('Step 3: is the slope real?', '<p><b>H₀:</b> β₁ = 0 &nbsp; <b>H₁:</b> β₁ ≠ 0</p><p>Standard error of the estimate = √(4.293 / 4) = 1.036<br>Standard error of the slope = 1.036 / √37.5 = 0.169</p><p>t = 4.213 / 0.169 = <b>24.9</b></p><p>With df = n − 2 = 4 the critical value is 2.776, so <b>reject H₀</b>. Ad spend does help to predict sales.</p>'),
 ('Step 4: predict sales for ₹7,000 of ads', '<p>ŷ = 16.827 + 4.213 × 7 = <b>46.32</b>, which is about ₹46,320.</p>' + table(['95% interval', 'For', 'Margin', 'Range'], [['Confidence', 'Average sales in all weeks with this spend', '± 1.37', '44.95 to 47.69'], ['Prediction', 'Sales in one single week', '± 3.19', '43.13 to 49.51']]) + '<p>The prediction interval is always wider, because one week varies more than an average does.</p>' + box('trap', 'Do not predict outside the data', 'The spends here run from 2 to 9. Nothing in this data tells you what happens at 30.')),
 ])

guide('mann-whitney-wilcoxon-kruskal-wallis-examples',
 'Mann-Whitney, Wilcoxon and Kruskal-Wallis Tests: Solved Examples',
 'Non-parametric tests: three solved examples',
 'Mann-Whitney U, Wilcoxon signed-rank and Kruskal-Wallis tests worked by hand, with rankings, test statistics and critical values.',
 'These tests replace the values with their ranks, so they work when data is skewed, has outliers or is only an ordering. Rank the smallest value 1.',
 13, [
 ('Which one do you need?', table(['Data', 'Rank-based test', 'Replaces'], [['Two separate groups', 'Mann–Whitney U', 'Two-sample t-test'], ['The same group twice', 'Wilcoxon signed-rank', 'Paired t-test'], ['Three or more groups', 'Kruskal–Wallis', 'One-way ANOVA']])),
 ('Mann–Whitney U: two separate groups', '<p>Waiting times in minutes at two clinics. Do they differ at the 5% level?</p>' + table(['Clinic', 'Times', 'Ranks', 'Rank sum'], [['A', '12, 15, 11, 18, 14, 13', '2, 5, 1, 8, 4, 3', '23'], ['B', '17, 21, 19, 16, 22, 20', '7, 11, 9, 6, 12, 10', '55']]) + '<p>Rank all 12 values together. As a check, the ranks add up to 12 × 13 / 2 = 78, and 23 + 55 = 78.</p><p>U<sub>A</sub> = 23 − (6 × 7) / 2 = 2, and U<sub>B</sub> = 55 − 21 = 34. Use the smaller one: <b>U = 2</b>.</p><p>For groups of 6 and 6 the two-tailed 5% critical value is 5. Since 2 is less than or equal to 5, <b>reject H₀</b> (p ≈ 0.009). Clinic A has shorter waits.</p>'),
 ('Wilcoxon signed-rank: before and after', '<p>Eight employees are scored before and after training. Did the scores change?</p>' + table(['Before', 'After', 'Difference', 'Rank'], [['72', '78', '+6', '5'], ['65', '70', '+5', '4'], ['80', '79', '−1', '1'], ['58', '67', '+9', '8'], ['77', '85', '+8', '7'], ['69', '72', '+3', '3'], ['74', '81', '+7', '6'], ['61', '63', '+2', '2']]) + '<p>Rank the differences by size and ignore the sign. Then add up the ranks for each sign.</p><p>W⁺ = 35 and W⁻ = 1, so <b>W = 1</b>. The two always add up to 8 × 9 / 2 = 36.</p><p>For n = 8 the two-tailed 5% critical value is 3. Since 1 is less than or equal to 3, <b>reject H₀</b> (p ≈ 0.016). Scores went up.</p>'),
 ('Kruskal–Wallis: three groups', '<p>Test scores under three teaching methods, with ranks from 1 to 15.</p>' + table(['Method', 'Scores', 'Ranks', 'Rank sum'], [['1', '68, 72, 77, 65, 70', '2, 6, 9, 1, 4', '22'], ['2', '81, 85, 79, 88, 83', '12, 14, 11, 15, 13', '65'], ['3', '74, 71, 78, 76, 69', '7, 5, 10, 8, 3', '33']]) + '<p>H = 12 / (n(n + 1)) × Σ(R² / nᵢ) − 3(n + 1)</p><p>H = 12 / 240 × (96.8 + 845 + 217.8) − 48 = 57.98 − 48 = <b>9.98</b></p><p>With df = 2 the critical value is 5.991, so <b>reject H₀</b> (p ≈ 0.007). At least one method gives different scores.</p>'),
 ('Two rules that catch people out', box('trap', 'Small U or W means significant', 'For Mann–Whitney and Wilcoxon, reject when the statistic is <b>less than or equal to</b> the table value. Kruskal–Wallis works the usual way: reject when H is large.') + box('tip', 'Ties share the average rank', 'If two values tie for ranks 4 and 5, give both 4.5. For Wilcoxon, drop any pair whose difference is zero and reduce n.')),
 ])
