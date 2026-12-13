"""Atlas v5.05 · neuroprogresión del trastorno bipolar: hipótesis, biomarcadores por estadio y su crítica (P1299–P1316).

Fichas P verificadas en PubMed el 11-dic-2026 (PMID, DOI, volumen y páginas). Formato: (clave, título, autores, cita,
DOI, PMID). P1299, P1301, P1303, P1305, P1306 y P1311 se citan por el texto completo; el resto, por su resumen.
"""

REFS160 = [
    ('P1299', 'Biological Pathways Associated with Neuroprogression in Bipolar Disorder.',
     'B Wollenhaupt-Aguiar, F Kapczinski, B Pfaffenseller',
     'Brain Sci. 2021 Feb 12;11(2):228.', '10.3390/brainsci11020228', '33673277'),
    ('P1300', 'Insulin Resistance and Blood-Brain Barrier Dysfunction Underlie Neuroprogression in Bipolar Disorder.',
     'C Calkin, C McClelland, K Cairns, L Kamintsky, A Friedman',
     'Front Psychiatry. 2021 May 25;12:636174.', '10.3389/fpsyt.2021.636174', '34113269'),
    ('P1301', 'Biomarkers of neuroprogression and late staging in bipolar disorder: A systematic review.',
     'S Grewal, S McKinlay, F Kapczinski, B Pfaffenseller, B Wollenhaupt-Aguiar',
     'Aust N Z J Psychiatry. 2023 Mar;57(3):328-343.', '10.1177/00048674221091731', '35403455'),
    ('P1302', 'Brain-derived neurotrophic factor and inflammatory markers in patients with early- vs. late-stage '
              'bipolar disorder.',
     'M Kauer-Sant\'Anna, F Kapczinski, A C Andreazza, D J Bond, R W Lam, L T Young, L N Yatham',
     'Int J Neuropsychopharmacol. 2009 May;12(4):447-58.', '10.1017/S1461145708009310', '18771602'),
    ('P1303', 'Bipolar disorder: staging and neuroprogression.',
     'A A Rodrigues, A R Rosa, M Kunz, B Ascoli, F Kapczinski',
     'Psychiatr Pol. 2014 Mar-Apr;48(2):231-43.', '', '25016762'),
    ('P1304', 'Comparison of executive dysfunction, proinflammatory cytokines, and appetite hormones between '
              'first-episode and multiple-episode bipolar disorders.',
     'K L Huang, M H Chen, J W Hsu, S J Tsai, Y M Bai',
     'CNS Spectr. 2023 Jun;28(3):351-356.', '10.1017/S1092852922000761', '35485725'),
    ('P1305', 'Areas of controversy in neuroprogression in bipolar disorder.',
     'I C Passos, B Mwangi, E Vieta, M Berk, F Kapczinski',
     'Acta Psychiatr Scand. 2016 Aug;134(2):91-103.', '10.1111/acps.12581', '27097559'),
    ('P1306', 'A critical overview of the clinical evidence supporting the concept of neuroprogression in bipolar '
              'disorder.',
     'D J Martino, C Samamé, E Marengo, A Igoa, S A Strejilevich',
     'Psychiatry Res. 2016 Jan 30;235:1-6.', '10.1016/j.psychres.2015.12.012', '26723135'),
    ('P1307', 'Clinical definitions of sensitisation in affective disorder: a case register study of prevalence and '
              'prediction.',
     'L V Kessing, P B Mortensen, T G Bolwig',
     'J Affect Disord. 1998 Jan;47(1-3):31-9.', '10.1016/s0165-0327(97)00081-5', '9476741'),
    ('P1308', 'Clinical consequences of sensitisation in affective disorder: a case register study.',
     'L V Kessing, P B Mortensen, T G Bolwig',
     'J Affect Disord. 1998 Jan;47(1-3):41-7.', '10.1016/s0165-0327(97)00128-6', '9476742'),
    ('P1309', 'Recurrence in affective disorder: analyses with frailty models.',
     'L V Kessing, E W Olsen, P K Andersen',
     'Am J Epidemiol. 1999 Mar 1;149(5):404-11.', '10.1093/oxfordjournals.aje.a009827', '10067899'),
    ('P1310', 'Episode cycles with increasing recurrences in first-episode bipolar-I disorder patients.',
     'R J Baldessarini, P Salvatore, H M K Khalsa, H Imaz-Etxeberria, A Gonzalez-Pinto, M Tohen',
     'J Affect Disord. 2012 Jan;136(1-2):149-154.', '10.1016/j.jad.2011.08.037', '21943930'),
    ('P1311', 'Neuroprogression and Cognitive Functioning in Bipolar Disorder: A Systematic Review.',
     'T Cardoso, I E Bauer, T D Meyer, F Kapczinski, J C Soares',
     'Curr Psychiatry Rep. 2015 Sep;17(9):75.', '10.1007/s11920-015-0605-x', '26257147'),
    ('P1312', 'Clinical staging in bipolar disorder: focus on cognition and functioning.',
     'A R Rosa, P V S Magalhães, L Czepielewski, M V Sulzbach, P D Goi, E Vieta, C S Gama, F Kapczinski',
     'J Clin Psychiatry. 2014 May;75(5):e450-6.', '10.4088/JCP.13m08625', '24922497'),
    ('P1313', 'Longitudinal analysis of cognitive performances in recent-onset and late-life Bipolar Disorder: A '
              'systematic review and meta-analysis.',
     'A Szmulewicz, M P Valerio, D J Martino',
     'Bipolar Disord. 2020 Feb;22(1):28-37.', '10.1111/bdi.12841', '31541587'),
    ('P1314', 'Cognitive Decline and Illness Progression in Bipolar Disorder.',
     'I S Ji, K M Teopiz, W Cheung, et al.',
     'Adv Ther. 2026;43(4):1439-1485.', '10.1007/s12325-026-03527-1', '41770481'),
    ('P1315', 'Longitudinal Structural Brain Changes in Bipolar Disorder: A Multicenter Neuroimaging Study of 1232 '
              'Individuals by the ENIGMA Bipolar Disorder Working Group.',
     'C Abé, C R K Ching, B Liberg, et al. (73 autores)',
     'Biol Psychiatry. 2022;91(6):582-592.', '10.1016/j.biopsych.2021.09.008', '34809987'),
    ('P1316', 'Risk of dementia in bipolar disorder and the interplay of lithium: a systematic review and '
              'meta-analyses.',
     'J Velosa, A Delgado, E Finger, M Berk, F Kapczinski, T de Azevedo Cardoso',
     'Acta Psychiatr Scand. 2020 Jun;141(6):510-521.', '10.1111/acps.13153', '31954065'),
]
