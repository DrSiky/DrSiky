"""Atlas v4.1 · lote 74 · fuentes de las cuatro láminas nuevas: TEC, esketamina, cariprazina y lumateperona en la depresión bipolar
(P870–P891) y tres fichas de la FDA (N74–N76).

Metadatos y resúmenes verificados en PubMed el 3-dic-2026. Fichas y cartas de aprobación consultadas en Drugs@FDA el mismo día.
Formato: (clave, título, autores, cita, DOI, PMID).
"""

REFS92 = [
    # TEC
    ('P870', 'Treatment-resistant bipolar depression: a randomized controlled trial of electroconvulsive therapy versus algorithm-based '
     'pharmacological treatment.', 'H K Schoeyen, U Kessler, O A Andreassen et al.', 'Am J Psychiatry. 2015;172(1):41-51.',
     '10.1176/appi.ajp.2014.13111517', '25219389'),
    ('P871', 'The effect of electroconvulsive therapy on neurocognitive function in treatment-resistant bipolar disorder depression.',
     'U Kessler, H K Schoeyen, O A Andreassen et al.', 'J Clin Psychiatry. 2014;75(11):e1306-13.', '10.4088/JCP.13m08960', '25470096'),
    ('P872', 'Right unilateral electroconvulsive therapy does not cause more cognitive impairment than pharmacologic treatment in '
     'treatment-resistant bipolar depression: A 6-month randomized controlled trial follow-up study.',
     'J Bjoerke-Bertheussen, H Schoeyen, O A Andreassen et al.', 'Bipolar Disord. 2018;20(6):531-538.', '10.1111/bdi.12594', '29267990'),
    ('P873', 'ECT beyond unipolar major depression: systematic review and meta-analysis of electroconvulsive therapy in bipolar depression.',
     'A Bahji, E R Hawken, A A Sepehry et al.', 'Acta Psychiatr Scand. 2019;139(3):214-226.', '10.1111/acps.12994', '30506992'),
    ('P874', 'Caution should be advised when recommending increased use of ECT based on low-quality evidence.', 'K Munkholm',
     'Acta Psychiatr Scand. 2019;139(5):485-486. Carta.', '10.1111/acps.13025', '30868565'),
    ('P875', 'Electroconvulsive Therapy in Mania: A Review of 80 Years of Clinical Experience.', 'A Elias, N Thomas, H A Sackeim',
     'Am J Psychiatry. 2021;178(3):229-239.', '10.1176/appi.ajp.2020.20030238', '33167675'),
    ('P876', 'Efficacy and safety of electroconvulsive therapy plus medication versus medication alone in acute mania: A meta-analysis of '
     'randomized controlled trials.', 'J Zhang, G Wang, X Yang, K Gao', 'Psychiatry Res. 2021;302:114019.',
     '10.1016/j.psychres.2021.114019', '34058715'),
    ('P877', 'Treatment of Electroconvulsive Therapy-Emergent Hypomania and Mania: A Systematic Review of the Literature.',
     'A A Cloutier, S J Seiner, H V Solomon et al.', 'J Clin Psychiatry. 2021;83(1):21r13911.', '10.4088/JCP.21r13911', '34792870'),
    # esketamina
    ('P878', 'Treating bipolar depression with esketamine: Safety and effectiveness data from a naturalistic multicentric study on '
     'esketamine in bipolar versus unipolar treatment-resistant depression.', 'G Martinotti, B Dell\'Osso, G Di Lorenzo et al.; REAL-ESK',
     'Bipolar Disord. 2023;25(3):233-244.', '10.1111/bdi.13296', '36636839'),
    ('P879', 'Effectiveness of repeated Esketamine nasal spray administration on anhedonic symptoms in treatment-resistant bipolar and '
     'unipolar depression: A secondary analysis from the REAL-ESK study group.', 'G d\'Andrea, C Cavallotto, M Pettorruso et al.',
     'Psychiatry Res. 2025;352:116655.', '10.1016/j.psychres.2025.116655', '40865291'),
    ('P880', 'Efficacy and Safety of Ketamine/Esketamine in Bipolar Depression in a Clinical Setting.',
     'M C Santucci, M Ansari, S Nikayin et al.', 'J Clin Psychiatry. 2024;85(4):24m15376.', '10.4088/JCP.24m15376', '39361411'),
    ('P881', 'Risk of manic switch and suicidal outcomes in bipolar depression treated with esketamine: A one-year retrospective cohort '
     'study of 2126 patients.', 'T H Liu, J Y Wu, P Y Huang et al.', 'Eur Neuropsychopharmacol. 2025;99:3-12.',
     '10.1016/j.euroneuro.2025.07.006', '40774133'),
    ('P882', 'Esketamine in bipolar depression: Unreproducible data.', 'L C Wang, J Wang',
     'Eur Neuropsychopharmacol. 2026;106:112765. Carta, sin resumen.', '10.1016/j.euroneuro.2026.112765', '41576623'),
    ('P883', 'Efficacy of racemic ketamine or esketamine monotherapy for reducing suicidal ideation in uni- or bipolar depression: a '
     'systematic review and meta-analysis.', 'J Li, L Ma, H Sun et al.', 'Eur Arch Psychiatry Clin Neurosci. 2025;275(5):1359-1371.',
     '10.1007/s00406-024-01920-x', '39382685'),
    # cariprazina
    ('P884', 'An 8-Week Randomized, Double-Blind, Placebo-Controlled Evaluation of the Safety and Efficacy of Cariprazine in Patients With '
     'Bipolar I Depression.', 'S Durgam, W Earley, A Lipschitz et al.', 'Am J Psychiatry. 2016;173(3):271-81.',
     '10.1176/appi.ajp.2015.15020164', '26541814'),
    ('P885', 'Cariprazine Treatment of Bipolar Depression: A Randomized Double-Blind Placebo-Controlled Phase 3 Study.',
     'W Earley, M V Burgess, L Rekeda et al.', 'Am J Psychiatry. 2019;176(6):439-448.', '10.1176/appi.ajp.2018.18070824', '30845817'),
    ('P886', 'Efficacy and safety of cariprazine in bipolar I depression: A double-blind, placebo-controlled phase 3 study.',
     'W R Earley, M V Burgess, B Khan et al.', 'Bipolar Disord. 2020;22(4):372-384.', '10.1111/bdi.12852', '31628698'),
    ('P887', 'Evaluation of cariprazine in the treatment of bipolar I and II depression: a randomized, double-blind, placebo-controlled, '
     'phase 2 trial.', 'L N Yatham, E Vieta, W Earley', 'Int Clin Psychopharmacol. 2020;35(3):147-156.',
     '10.1097/YIC.0000000000000307', '32058426'),
    ('P888', 'Cariprazine efficacy in bipolar I depression with and without concurrent manic symptoms: post hoc analysis of 3 randomized, '
     'placebo-controlled studies.', 'R S McIntyre, T Suppes, W Earley et al.', 'CNS Spectr. 2020;25(4):502-510.',
     '10.1017/S1092852919001287', '31576791'),
    # lumateperona
    ('P889', 'Adjunctive lumateperone (ITI-007) in the treatment of bipolar depression: Results from a randomized placebo-controlled '
     'clinical trial.', 'T Suppes, S Durgam, S G Kozauer et al.', 'Bipolar Disord. 2023;25(6):478-488.', '10.1111/bdi.13310', '36779257'),
    ('P890', 'The Efficacy of Lumateperone in Patients With Bipolar Depression With Mixed Features.',
     'R S McIntyre, S Durgam, J Huo et al.', 'J Clin Psychiatry. 2023;84(3):22m14739.', '10.4088/JCP.22m14739', '37103915'),
    ('P891', 'Lumateperone for the Treatment of Major Depressive Disorder With Mixed Features or Bipolar Depression With Mixed Features: A '
     'Randomized Placebo-Controlled Trial.', 'S Durgam, S G Kozauer, W R Earley et al.', 'J Clin Psychopharmacol. 2025;45(2):67-75.',
     '10.1097/JCP.0000000000001964', '39946099'),
    # auditoría de marcas (lote 75): fuente primaria de la razón 39 a 1 del bipolar II
    ('P892', 'A prospective investigation of the natural history of the long-term weekly symptomatic status of bipolar II disorder.',
     'L L Judd, H S Akiskal, P J Schettler et al.', 'Arch Gen Psychiatry. 2003;60(3):261-9.', '10.1001/archpsyc.60.3.261', '12622659'),
    # refuerzo de láminas (lote 75): estadiaje y mortalidad
    ('P893', 'The progress in the field of clinical staging for mental disorders within the last decade: an updated systematic review.',
     'S L Clarke, N Soons, A C Videler et al.', 'Front Psychiatry. 2024;15:1473051.', '10.3389/fpsyt.2024.1473051', '39882165'),
    ('P894', 'Instruments that prospectively predict bipolar disorder - A systematic review.',
     'A Ratheesh, M Berk, C G Davey, P D McGorry, S M Cotton', 'J Affect Disord. 2015;179:65-73.', '10.1016/j.jad.2015.03.025', '25845751'),
    ('P895', 'Life expectancy and years of potential life lost in bipolar disorder: systematic review and meta-analysis.',
     'J K N Chan, C H Y Tong, C S M Wong, E Y H Chen, W C Chang', 'Br J Psychiatry. 2022;221(3):567-576. Corrección: 2022;221(4):647-648.',
     '10.1192/bjp.2022.19', '35184778'),
    ('P896', 'Prevalence of chronic kidney disease in people with severe mental illness: systematic review and meta-analysis.',
     'C Carswell, R E Nisbet, J Khan et al.', 'Br J Psychiatry. 2026 (26-may; en línea):1-15.', '10.1192/bjp.2026.10659', '42187349'),
    # fichas de la FDA
    ('N74', 'Vraylar (NDA 204370): carta de aprobación del suplemento S-006 (24-may-2019, depresión del bipolar I) y revisión '
     'conjunta del suplemento.', 'US Food and Drug Administration (Drugs@FDA).', 'Consultado el 3-dic-2026.',
     'accessdata.fda.gov · NDA 204370', ''),
    ('N75', 'Caplyta (NDA 209500): carta de aprobación de los suplementos S-005 y S-006 (17-dic-2021, depresión del bipolar I o II, '
     'en monoterapia y con litio o valproato) y ficha de junio de 2023 (sección 14.2).', 'US Food and Drug Administration (Drugs@FDA).',
     'Consultado el 3-dic-2026.', 'accessdata.fda.gov · NDA 209500', ''),
    ('N76', 'Spravato (NDA 211243): ficha vigente (suplemento S-016, 2025), indicaciones en el trastorno depresivo mayor.',
     'US Food and Drug Administration (Drugs@FDA).', 'Consultado el 3-dic-2026.', 'accessdata.fda.gov · NDA 211243', ''),
]
