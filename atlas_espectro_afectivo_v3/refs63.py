"""Atlas v4.0 · lote 18 · los ISRS por separado: referencias nuevas (P410–P418, N34–N41).

Metadatos de P410–P418 verificados en PubMed el 1-dic-2026 (Tohen 2003, Sachs 2007, Sidor 2011, McElroy 2010, Post 2006,
Gijsman 2004, Leverich 2006, Viktorin 2014, Tondo 2010, CANMAT/ISBD 2018, BAP 2016 y NICE CG185 ya figuran como P255, P256,
P257, P360, P211, P212, P216, P38, P39, P91, P300 y N13). N34–N39 son las fichas de la FDA de los seis ISRS en DailyMed y N40
la de la combinación olanzapina-fluoxetina; N41 reúne las seis fichas técnicas españolas de CIMA. Consultadas el 1-dic-2026.
Formato: (clave, título, autores, cita, DOI o identificador, PMID).
"""

REFS63 = [
    ('P410', 'Double-blind, placebo-controlled comparison of imipramine and paroxetine in the treatment of bipolar depression.',
     'C B Nemeroff, D L Evans, L Gyulai et al.', 'Am J Psychiatry. 2001;158(6):906-12.', '10.1176/appi.ajp.158.6.906',
     '11384898'),
    ('P411', 'A randomized trial comparing paroxetine and venlafaxine in the treatment of bipolar depressed patients taking mood '
     'stabilizers.', 'E Vieta, A Martínez-Arán, J M Goikolea et al.', 'J Clin Psychiatry. 2002;63(6):508-12.',
     '10.4088/jcp.v63n0607', '12088162'),
    ('P412', 'Efficacy and safety of fluoxetine in treating bipolar II major depressive episode.',
     'J D Amsterdam, F García-España, J Fawcett et al.', 'J Clin Psychopharmacol. 1998;18(6):435-40.',
     '10.1097/00004714-199812000-00003', '9864074'),
    ('P413', 'Efficacy and safety of long-term fluoxetine versus lithium monotherapy of bipolar II disorder: a randomized, '
     'double-blind, placebo-substitution study.', 'J D Amsterdam, J Shults', 'Am J Psychiatry. 2010;167(7):792-800.',
     '10.1176/appi.ajp.2009.09020284', '20360317'),
    ('P414', 'Randomized, double-blind pilot trial comparing lamotrigine versus citalopram for the treatment of bipolar '
     'depression.', 'A Schaffer, P Zuker, A Levitt', 'J Affect Disord. 2006;96(1-2):95-9.', '10.1016/j.jad.2006.05.023',
     '16820213'),
    ('P415', 'SSRIs as mood stabilizers for Bipolar II Disorder? A proof of concept study.',
     'G Parker, L Tully, A Olley et al.', 'J Affect Disord. 2006;92(2-3):205-14.', '10.1016/j.jad.2006.01.024', '16516304'),
    ('P416', 'Induction of mania with selective serotonin re-uptake inhibitors and tricyclic antidepressants.',
     'M Peet', 'Br J Psychiatry. 1994;164(4):549-50.', '10.1192/bjp.164.4.549', '8038948'),
    ('P417', 'The International Society for Bipolar Disorders (ISBD) task force report on antidepressant use in bipolar '
     'disorders.', 'I Pacchiarotti, D J Bond, R J Baldessarini et al.', 'Am J Psychiatry. 2013;170(11):1249-62.',
     '10.1176/appi.ajp.2013.13020185', '24030475'),
    ('P418', 'Safety and efficacy of adjunctive second-generation antidepressant therapy with a mood stabiliser or an atypical '
     'antipsychotic in acute bipolar depression: a systematic review and meta-analysis of randomised placebo-controlled trials.',
     'A McGirr, P A Vöhringer, S N Ghaemi et al.', 'Lancet Psychiatry. 2016;3(12):1138-1146.',
     '10.1016/S2215-0366(16)30264-4', '28100425'),
    ('N34', 'Prozac (fluoxetine) capsules. Full prescribing information.', 'US Food and Drug Administration (DailyMed).',
     'Aprobación inicial 1987; versión de 8-ene-2026. Consultada el 1-dic-2026.', 'dailymed · c88f33ed', ''),
    ('N35', 'Paxil (paroxetine) tablets and oral suspension. Full prescribing information.',
     'US Food and Drug Administration (DailyMed).', 'Aprobación inicial 1992; revisada 9/2026. Consultada el 1-dic-2026.',
     'dailymed · ef3b5cbe', ''),
    ('N36', 'Zoloft (sertraline) tablets and oral solution. Full prescribing information.',
     'US Food and Drug Administration (DailyMed).', 'Aprobación inicial 1991; revisada 8/2023. Consultada el 1-dic-2026.',
     'dailymed · fda754f6', ''),
    ('N37', 'Celexa (citalopram) tablets. Full prescribing information.', 'US Food and Drug Administration (DailyMed).',
     'Aprobación inicial 1998; revisada 10/2023. Consultada el 1-dic-2026.', 'dailymed · 4259d9b1', ''),
    ('N38', 'Lexapro (escitalopram) tablets and oral solution. Full prescribing information.',
     'US Food and Drug Administration (DailyMed).', 'Aprobación inicial 2002; revisada 4/2024. Consultada el 1-dic-2026.',
     'dailymed · 13bb8267', ''),
    ('N39', 'Fluvoxamine maleate tablets. Full prescribing information.', 'US Food and Drug Administration (DailyMed).',
     'Genérico (Apotex); aprobación inicial 1994; versión de 11-sep-2026. Consultada el 1-dic-2026.', 'dailymed · 6eeb14df', ''),
    ('N40', 'Olanzapine and fluoxetine capsules. Full prescribing information.', 'US Food and Drug Administration (DailyMed).',
     'Genérico (Par); aprobación inicial 2003; revisada 7/2026. Consultada el 1-dic-2026.', 'dailymed · 2f6ceda3', ''),
    ('N41', 'Fichas técnicas de Prozac, Seroxat, Besitran, Seropram, Cipralex y Dumirox.',
     'Agencia Española de Medicamentos y Productos Sanitarios (CIMA).',
     'Textos revisados en 12/2020, 10/2025, 7/2025, 10/2023, 11/2024 y 6/2021. Consultadas el 1-dic-2026.',
     'cima.aemps.es · 57954, 59468, 59718, 63564, 65230, 58212', ''),
]
