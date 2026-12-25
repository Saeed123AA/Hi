# Can pancreatic cancer be found early?

*Last checked: 25 December 2026. AI-assisted draft, not yet reviewed by an expert. Not medical advice.*

## Short answer

For people at high inherited risk, yes: regular scans find more cancers early, and those patients lived longer in the studies so far. For everyone else, no test is good enough yet. The main problem is false alarms, because the disease is rare.

## Why it matters

- About 13% of US patients survive five years [1].
- When it is caught before it spreads, that is about 44%, but only about 17% of patients are caught then [1].
- The US Preventive Services Task Force recommends against screening adults without symptoms. This does not apply to people with certain inherited syndromes or familial pancreatic cancer [2].

## What the evidence shows

### 1. Yearly scans for high-risk people (stronger, but small numbers)

- In the CAPS5 study, 1,461 high-risk people were enrolled. Nine cancers were found during surveillance, and seven of them were stage I [3].
- A later comparison put 26 high-risk patients next to 1,504 matched US patients. Median survival was 61.7 months against 8.0 months [4].

**Caution:** only 26 patients, and not a randomized trial. Finding a cancer sooner can make survival look longer even if the person does not live longer (lead-time bias). The authors adjusted for this, but that cannot fully remove the doubt.

### 2. New diabetes after 50 as a warning sign (early)

The ENDPAC score uses age, weight change and blood sugar to pick out people whose new diabetes may be caused by cancer.

- In 70,050 people in England, 185 (0.26%) developed pancreatic cancer. The score separated them moderately well (AUC 0.733), but only 0.6% of people it flagged had cancer [5].
- In a US health system, 99 of 13,947 (0.7%) developed it within three years. A score of 3 or more caught 62.6% of them [6].

**Caution:** most people with new diabetes do not have cancer. The score may help choose who gets a further test. It is not a diagnosis.

### 3. AI reading CT scans (early, promising)

- PANORAMA: AI scored 0.92 against 0.88 for 68 radiologists on the same scans (AUROC, where 1.0 is perfect) [7].
- PANDA: on scans without contrast dye from 20,530 patients, AI found pancreatic lesions with 92.9% sensitivity and 99.9% specificity [8].

**Caution:** both looked back at existing scans. PANDA was trained mostly on East Asian patients. Neither result shows that patients live longer.

### 4. Blood tests (early, partly company-reported)

- PancreaSure: 78.2% sensitivity and 93.5% specificity for stage I and II in one study, then 76.5% and 87.8% in a second [9].
- Freenome's SimpleScreen Pancreatic: 90.8% sensitivity at 97% specificity, in 108 cases and 149 controls [10].

**Caution:** the Freenome figures are company topline results from December 2026. We found no sign of peer review, and the test is not FDA-approved. Studies that compare known patients with controls often look better than real-life use.

## Why a "97% accurate" test can still fail

We ran the Freenome figures through `tools/screening_calculator.py`. This is our own arithmetic, not a study result.

| Per 100,000 people | General public (about 13 cases) [2] | New diabetes (about 710 cases) [6] |
|---|---|---|
| Cancers found | 12 | 645 |
| False alarms | 3,000 | 2,979 |
| Chance a positive is real | 0.4% | 17.8% |

The same test is about 45 times more trustworthy in the second group. **So choosing who to test may matter as much as building a better test.**

This is simplified. It treats one year of new cases (general public) and three years of cases (new diabetes) as if the cancers were all present and detectable on test day. That probably makes the test look better than it would be.

## Open questions

1. Does combining steps, such as a diabetes score, then a blood test, then an AI-read scan, cut false alarms enough?
2. Do people found this way live longer, or only find out sooner?
3. Do the AI tools work equally well across ethnic groups and scanner types?

Trials to watch: the Early Detection Initiative ([NCT04662879](https://clinicaltrials.gov/study/NCT04662879)) tests the ENDPAC approach going forward in time. Mayo Clinic's [AI-PACED](https://www.mayo.edu/research/clinical-trials/cls-20595012) pairs AI-read CT with ENDPAC.

## Sources

1. Lustgarten Foundation, on American Cancer Society *Cancer Facts & Figures 2026*. [Link](https://lustgarten.org/new-report-acs-cancer-facts-figures-2026-report-five-year-relative-survival-rate-for-pancreatic-cancer-remains-at-13/)
2. USPSTF, *Pancreatic Cancer: Screening*, 2019. [Link](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/pancreatic-cancer-screening). Incidence of 12.9 per 100,000 per year from the [AAFP copy](https://www.aafp.org/afp/2019/1215/od1).
3. Dbouk et al., *J Clin Oncol*, 2022. [Link](https://pubmed.ncbi.nlm.nih.gov/35704792/)
4. *Pancreatic Cancer Surveillance and Survival of High-Risk Individuals*, *JAMA Oncol*, 2024. [Link](https://edrn.cancer.gov/data-and-resources/publications/38959011-pancreatic-cancer-surveillance-and-survival-of-high-risk-individuals/)
5. Price et al., *Br J Gen Pract*, 2026. [Link](https://www.phc.ox.ac.uk/publications/publication_modal/2441825)
6. *Validation of the END-PAC Model in a Diverse and Integrated Healthcare Setting*, *Dig Dis Sci*. [Link](https://link.springer.com/article/10.1007/s10620-020-06139-z)
7. PANORAMA study, *Lancet Oncol*, 2026. [Link](https://research.rug.nl/en/publications/artificial-intelligence-and-radiologists-in-pancreatic-cancer-det/)
8. Cao et al., *Nat Med*, 2023. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10719100)
9. PancreaSure secondary analysis, *J Clin Med*, 2026. [Link](https://doi.org/10.3390/jcm15197355)
10. *Clinical Lab Products*, December 2026, on Freenome's announcement. [Link](https://clpmag.com/disease-states/cancer/freenome-blood-tests-early-pancreatic-liver-cancer-validation/)

**How these were read:** abstracts, search extracts or web summaries, not full papers. Source 8 was read in part. An expert review should start from the full papers.
